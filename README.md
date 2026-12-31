# AWS EC2 Cost-Saving Scheduler
Lambda (Python, boto3) that stops and starts EC2 instances tagged `AutoSchedule=true`.

1. Create a Python Lambda with `lambda_function.py`, attach `iam_policy.json` to its role, set timeout to 30s.
2. Create two EventBridge Scheduler schedules targeting it, with input `{"action":"stop"}` and `{"action":"start"}`.
3. Test with a tagged instance and check CloudWatch Logs.
