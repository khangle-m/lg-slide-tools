# Share only the LG skill

## The file to share

Send **lg-slide-kit-v0.2.1.zip**. It contains only the LG slide plugin, its references, synthetic examples, inspector and license. The recipient uploads this ZIP into Claude. No GitHub account invitation or publisher credential is needed.

For a legacy skill upload, send **lg-business-slides-v0.2.1.zip** instead. Do not give someone GitHub account credentials or broad repository access just to install either file.

## What stays private

This public repository contains only the LG kit. The owner's separate storage repositories stay private. This release does not add collaborators, change repository visibility or change GitHub app permissions. The source commit and owner documentation remain there for maintenance.

GitHub branch names and folders organize content. They do not provide separate read permissions within a personal repository. A collaborator who has access to that repository can read its contents, including other branches and history. Sharing the ZIP avoids granting access to that repository at all.

The public installation URL is https://github.com/khangle-m/lg-slide-tools. Keep unrelated documents out of this dedicated repository and keep the general storage repositories private. Never use a branch as a substitute for a separate repository when access must be isolated.

## Package access boundary

The installable LG plugin has no MCP server configuration, hooks, access tokens or GitHub authentication setup. The package does not connect the recipient to the publisher's accounts. The recipient's existing Claude permissions govern their own tools and data; the skill's instructions are not an independent security sandbox.

For GitHub's repository-level permission model, see [personal repository permissions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository).
