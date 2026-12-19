# Security policy

Report a security problem in Praxevant through GitHub's private vulnerability reporting: open the repository's **Security** tab and choose **Report a vulnerability**. Never open a public issue for it.

This covers the check scripts under `tools/` and `modules/*/tools/`, the trial scripts under `trials/`, the Prism sample, and any rule that would lead an agent into an unsafe action, such as running input it should not trust or exposing a secret. Only the latest release is supported.
