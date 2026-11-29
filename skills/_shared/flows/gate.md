# Gate (writing skills)

`brief`, `design`, `preview`, `edit` and `optimize` ask the gate before they run any other script of this plugin or change
anything in the website project. Saving the operator language comes before it. The call stands in the skill; the script is
`_shared/scripts/gate.py`. It only reads. Pass the site the person named, if any, and check first that the script exists.

- Exit `0` (`state: open`): go on with the skill and use `site` for its further calls; if `confirm` is true, say which site
  you use.
- Exit `2`: ask the question in `ask` with the `options`, then call the gate again with the answer as the site.
- Exit `1`: the gate is closed. Write the message from stderr unchanged and stop. Write no file, run no further script of
  this plugin, install nothing and do not repair or work around the cause. Do not run `setup` on your own; the message names
  the next step. A `detail` on stdout is diagnosis.
