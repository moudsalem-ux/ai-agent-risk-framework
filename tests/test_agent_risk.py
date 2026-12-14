import unittest
from agent_risk import decide

class TestPolicy(unittest.TestCase):
    def setUp(self):
        self.p={"t":{"workspaces":["demo"],"actions":["read","write"],"data_classes":["synthetic"],"batch_cap":2}}
        self.r={"tool":"t","workspace":"demo","action":"read","data_class":"synthetic","count":1}
    def check(self, **change): return decide(self.p, self.r | change)[0]
    def test_allowed(self): self.assertTrue(self.check())
    def test_tool(self): self.assertFalse(self.check(tool="unknown"))
    def test_workspace(self): self.assertFalse(self.check(workspace="other"))
    def test_action(self): self.assertFalse(self.check(action="delete"))
    def test_data(self): self.assertFalse(self.check(data_class="restricted"))
    def test_batch(self): self.assertFalse(self.check(count=3))
    def test_bool(self): self.assertFalse(self.check(count=True))
    def test_zero(self): self.assertFalse(self.check(count=0))
    def test_approval(self): self.assertFalse(self.check(action="write"))
    def test_approved(self): self.assertTrue(self.check(action="write",approved=True))
    def test_string_approval(self): self.assertFalse(self.check(action="write",approved="true"))
    def test_invalid(self): self.assertFalse(decide(self.p,None)[0])
