"""Isolated reproduction of SDK #5510's Critic refinement bypass.
Python 3.11+, standard library only. No LLM, Critic API or SDK installation.
Source code is loaded from a pinned checkout, verified against Git blob hashes.
"""
from __future__ import annotations
import argparse, ast, hashlib, logging, sys, unittest
from enum import StrEnum
from pathlib import Path
from types import SimpleNamespace as NS
from typing import Any
from urllib.request import urlopen

COMMIT = "92af93af2ac2dcbccda5da4c41a539b2ab7c6a8d"
VERSION = "1.73.1"
HASHES = {
  "openhands-sdk/openhands/sdk/agent/response_dispatch.py": "fafe9b940a0c6aa85cac5a6e50667a49c5e20c06",
  "openhands-sdk/openhands/sdk/agent/agent.py": "b4b17b50b2f4ee40b49ecbf5cdf68c56a01962b6",
  "openhands-sdk/openhands/sdk/agent/critic_mixin.py": "6473c1284bc1990884f6dc3beff396fe9d837713",
  "openhands-sdk/openhands/sdk/critic/base.py": "4d96bdb6b7f11e865820e9441ddf43c65ecb6b36",
  "openhands-sdk/pyproject.toml": "3b94338ba691b05f717efb6fae2f1fa204b97472"
}
ROOT = "openhands-sdk/openhands/sdk/"
FIRST = 0.5521184802055359
SECOND = 0.5144692659378052
THRESHOLD = .9
LIMIT = 3
ITERATIVE_REFINEMENT_ITERATION_KEY = "iterative_refinement_iteration"
logger = logging.getLogger("reproducer")
SRC = {}

def verify_and_load(root: Path, download: bool):
    for path, expected in HASHES.items():
        file = root / path
        if download and not file.exists():
            url = f"https://raw.githubusercontent.com/OpenHands/software-agent-sdk/{COMMIT}/{path}"
            file.parent.mkdir(parents=True, exist_ok=True)
            with urlopen(url, timeout=30) as response:
                file.write_bytes(response.read())
        data = file.read_bytes()
        actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if actual != expected:
            raise ValueError(f"Source hash mismatch: {path}: {actual} != {expected}")
        SRC[path] = data.decode()
        print("Verified", path, actual)
    assert f'version = "{VERSION}"' in SRC["openhands-sdk/pyproject.toml"]

def extract(path, cls, names):
    tree = ast.parse(SRC[ROOT+path])
    scope = tree if cls is None else next(x for x in tree.body if isinstance(x,ast.ClassDef) and x.name==cls)
    selected = [x for x in scope.body if isinstance(x,(ast.FunctionDef,ast.ClassDef)) and x.name in names]
    assert {x.name for x in selected} == set(names)
    for x in selected:
        if isinstance(x,ast.FunctionDef): x.decorator_list=[]
    mod = ast.Module(body=[ast.ImportFrom(module="__future__",names=[ast.alias(name="annotations")],level=0)]+selected,type_ignores=[])
    ns={}
    exec(compile(ast.fix_missing_locations(mod),f"<pinned upstream {path}>","exec"),globals(),ns)
    return {n:ns[n] for n in names}

class ConversationExecutionStatus(StrEnum):
    RUNNING="running"
    FINISHED="finished"

class State:
    def __init__(self, iteration=0):
        self.agent_state={} if not iteration else {ITERATIVE_REFINEMENT_ITERATION_KEY:iteration}
        self.execution_status=ConversationExecutionStatus.RUNNING
        self.events=[]
    def transition(self,status,reason):
        self.execution_status=status

class Model(NS):
    def model_copy(self,*,update):
        return type(self)(**(vars(self)|update))
class LLMConvertibleEvent: pass
class MessageEvent(Model,LLMConvertibleEvent): pass
class Message(Model): pass
class TextContent(Model): pass
class FinishAction: pass
class Critic:
    def __init__(self,score):
        self.mode="finish_and_message"
        self.iterative_refinement=NS(success_threshold=THRESHOLD,max_iterations=LIMIT)
        self.score=score
        self.calls=0
    def evaluate(self,**kwargs):
        self.calls+=1
        return NS(score=self.score,success=self.score>=THRESHOLD)
class Agent:
    def __init__(self,score):
        self.critic=Critic(score)
    def _maybe_emit_vllm_tokens(self,*args): pass
class Batch: pass

def bind():
    for n,f in extract("critic/base.py","CriticBase",["should_refine","get_followup_prompt"]).items(): setattr(Critic,n,f)
    for n,f in extract("agent/critic_mixin.py","CriticMixin",["_check_iterative_refinement","_evaluate_with_critic"]).items(): setattr(Agent,n,f)
    for n,f in extract("agent/response_dispatch.py","ResponseDispatchMixin",["_handle_content_response","_emit_message_event"]).items(): setattr(Agent,n,f)
    for n,f in extract("agent/agent.py","_ActionBatch",["finalize"]).items(): setattr(Batch,n,f)
    globals().update(extract("agent/response_dispatch.py",None,["classify_response","LLMResponseType"]))

def finish(a,s):
    c=NS(state=s); e=[]
    b=Batch(); b.ends_turn=False; b.has_finish=True; b.blocked_reasons={}
    b.action_events=[NS(id="finish",critic_result=NS(score=a.critic.score))]
    b.finalize(e.append,lambda action:a._check_iterative_refinement(c,action),lambda:s.transition(ConversationExecutionStatus.FINISHED,"finish"))
    s.events.extend(e)
    return e

def message(a,s,continues=False):
    c=NS(state=s); e=[]
    m=Message(role="assistant",content=[TextContent(text="Final report")],tool_calls=None)
    assert classify_response(m)==LLMResponseType.CONTENT
    a._handle_content_response(m,NS(id="r",attempt_id="a",continues_turn=continues),c,s,e.append,mask_secrets=False)
    s.events.extend(e)
    return e

def iteration(s):
    return s.agent_state.get(ITERATIVE_REFINEMENT_ITERATION_KEY,0)
def first():
    s=State(); a=Agent(FIRST); e=finish(a,s)
    assert s.execution_status=="running" and iteration(s)==1 and len(e)==1
    a.critic.score=SECOND
    return a,s

class Reproduction(unittest.TestCase):
    def test_01_cloud_sequence_content_only(self):
        a,s=first(); e=message(a,s)
        self.assertEqual(e[0].critic_result.score,SECOND)
        self.assertEqual(a.critic.calls,1)
        self.assertEqual(s.execution_status,"finished")
        self.assertEqual(iteration(s),1)
        self.assertEqual(len(e),1)
        print("Observed: first finish -> retry #1; second content -> FINISHED, 2 refinements unused")
    def test_02_same_score_explicit_finish(self):
        a,s=first(); e=finish(a,s)
        self.assertEqual(s.execution_status,"running")
        self.assertEqual(iteration(s),2)
        self.assertEqual(len(e),1)
        print("Control: first finish -> retry #1; second finish -> RUNNING, retry #2")
    def test_03_at_threshold(self):
        a=Agent(THRESHOLD); s=State(1)
        self.assertEqual(finish(a,s),[])
        self.assertEqual(s.execution_status,"finished")
    def test_04_max_iterations(self):
        a=Agent(SECOND); s=State(LIMIT)
        self.assertEqual(finish(a,s),[])
        self.assertEqual(s.execution_status,"finished")
    def test_05_provider_continuation(self):
        a,s=first(); e=message(a,s,True)
        self.assertEqual(e[0].critic_result.score,SECOND)
        self.assertEqual(s.execution_status,"running")
        self.assertEqual(iteration(s),1)
    def test_06_review_disabled(self):
        a=Agent(SECOND); a.critic.iterative_refinement=None; s=State(1)
        self.assertEqual(finish(a,s),[])
        self.assertEqual(s.execution_status,"finished")

class ProposedContract(unittest.TestCase):
    def test_terminal_message_low_score_refinement_should_continue(self):
        a,s=first(); message(a,s)
        self.assertEqual(s.execution_status,"running","Proposed acceptance criterion, not an established SDK contract")
        self.assertEqual(iteration(s),2)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-root",type=Path,required=True,help="Pinned SDK checkout or source cache")
    p.add_argument("--download",action="store_true",help="Download missing public source files only; no model calls")
    p.add_argument("--assert-contract",action="store_true",help="Run proposed regression criterion; expected red on this snapshot")
    opt=p.parse_args()
    print(f"Python {sys.version.split()[0]}; SDK source {VERSION}, commit {COMMIT}",flush=True)
    verify_and_load(opt.source_root,opt.download)
    bind()
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(ProposedContract if opt.assert_contract else Reproduction)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() else 1)
