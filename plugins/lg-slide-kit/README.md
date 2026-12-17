# LG slide kit

This standalone plugin helps Claude create and edit LG-style slides across work topics. The package contains its own skill instructions, reference guides, editable synthetic PowerPoint examples, and a read-only PPTX inspector. It does not require access to the publisher's GitHub account or repository.

## Install the ZIP in Claude

1. Open Claude and choose **Plugins → Add → Upload plugin**.
2. Select the `lg-slide-kit-v0.2.1.zip` file that was shared with you.
3. Open a chat and ask Claude to apply LG business slides. Supply your topic, content and an authorized template if required.

No GitHub login, invitation, access token or connection to the publisher's storage is required for this ZIP installation. This plugin defines no MCP connector, account authentication flow, or hooks. Any tools and data available in your Claude environment use your own permissions; this skill does not grant access to the publisher's data.

For Claude Code, unpack the plugin folder and load it with `claude --plugin-dir <path-to-lg-slide-kit>`, or copy the bundled `skills/lg-business-slides/` folder to your own skills directory. Use `/lg-slide-kit:lg-business-slides` for the plugin or `/lg-business-slides` for the copied skill.

The shared visual identity adapts to business reviews, research, proposals, strategy, roadmaps, processes, technical explanations, training and qualitative topics. eCRM-specific reporting is a separate optional reference.

The package is independent and not an official LG product. Original instructions, code and synthetic examples use the bundled MIT license. It contains no original internal reports, source-system screenshots, customer records, proprietary font files or LG logo. Verify the content and generated slide result for the actual task.
