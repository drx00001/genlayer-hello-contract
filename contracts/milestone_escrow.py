# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }

from genlayer import *


class MilestoneEscrow(gl.Contract):
    title: str
    criteria: str
    latest_evidence: str
    verdict: str
    released: bool

    def __init__(self, title: str, criteria: str):
        self.title = title
        self.criteria = criteria
        self.latest_evidence = ""
        self.verdict = "pending"
        self.released = False

    @gl.public.view
    def status(self) -> str:
        return self.verdict

    @gl.public.view
    def is_released(self) -> bool:
        return self.released

    @gl.public.write
    def submit_evidence(self, evidence: str) -> str:
        if self.released:
            raise gl.vm.UserError("Milestone already released")

        prompt = f"""
        You are adjudicating a GenLayer milestone escrow.

        Milestone title:
        {self.title}

        Acceptance criteria:
        {self.criteria}

        Submitted evidence:
        {evidence}

        Decide whether the evidence satisfies the criteria.
        Respond as JSON with:
        {{
          "accepted": true or false,
          "reason": "one short sentence"
        }}
        """

        def leader_fn():
            return gl.nondet.exec_prompt(prompt, response_format="json")

        def validator_fn(leaders_res) -> bool:
            if not isinstance(leaders_res, gl.vm.Return):
                return False
            my_result = leader_fn()
            return my_result["accepted"] == leaders_res.calldata["accepted"]

        result = gl.vm.run_nondet_unsafe(leader_fn, validator_fn)
        self.latest_evidence = evidence
        self.released = bool(result["accepted"])
        self.verdict = result["reason"]
        return self.verdict
