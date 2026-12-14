"""Offline illustrative policy checker; never executes tools."""
import json, sys

def decide(policy, request):
    if not isinstance(policy, dict) or not isinstance(request, dict):
        return False, "invalid_input"
    tool = request.get("tool")
    if not isinstance(tool, str) or tool not in policy:
        return False, "unknown_tool"
    rule = policy[tool]
    if request.get("workspace") not in rule.get("workspaces", []):
        return False, "workspace_denied"
    action = request.get("action")
    if action not in rule.get("actions", []):
        return False, "action_denied"
    if request.get("data_class") not in rule.get("data_classes", []):
        return False, "data_denied"
    count = request.get("count", 1)
    cap = rule.get("batch_cap", 0)
    if type(count) is not int or type(cap) is not int or not 1 <= count <= cap:
        return False, "batch_denied"
    if (action != "read" or rule.get("approval_required", False)) and request.get("approved") is not True:
        return False, "approval_required"
    return True, "within_declared_policy"

def main():
    with open(sys.argv[1], encoding="utf-8") as f: policy = json.load(f)
    with open(sys.argv[2], encoding="utf-8") as f: requests = json.load(f)
    for req in requests:
        allowed, reason = decide(policy, req)
        print(json.dumps({"id": req.get("id"), "allowed": allowed, "reason": reason}))

if __name__ == "__main__":
    main()
