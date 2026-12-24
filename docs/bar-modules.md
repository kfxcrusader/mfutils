# Bar module development

## Text module

The built-in `text` module displays a user-defined string without running a
command or polling the system. It is useful for labels, separators, short
messages, and static status text.

Example:

```toml
[modules.greeting]
type = "text"
text = "Welcome back"
format = "{}"

[layout]
left = ["greeting"]
center = ["clock"]
right = ["battery"]
```

The module uses the normal per-instance bar options, including formatting,
padding, scrolling width, and placement. Multiple text instances can be
configured independently by giving each one a unique name under
`[modules.NAME]`.

The text module is intentionally static in this first implementation. Dynamic
placeholders, richer formatting, and module-specific settings controls will be
added as part of the broader bar architecture work.
