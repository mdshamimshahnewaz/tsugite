# Examples

Everything in this folder belongs to **Clinic Desk**, a project that does not exist. It is an
appointment and patient desk for a small clinic with four doctors, built by a clinic manager
called Rahima, a developer called Tanvir, and Nusrat, who does QA part-time. It is here so
you can see what a Tsugite file looks like once someone has actually filled it in, and what
a working session with the agent looks like from the first message to the last.

**Agents never read this folder unless you ask them to.** Nothing here applies to your
project. Clinic Desk happens to use Go, PostgreSQL and a React web app; that is Clinic
Desk's choice, written in its own `tech-stack.md`, not something Tsugite expects of you.

The foundation and UI files show the project as it stood right after its kickoff and its
UI setup, in December 2026. The three sessions then carry it forward from there, so what
changed later — decision D-8, the "copy a value" intent — appears only in the sessions.

## Filled files

| File | Shows |
|---|---|
| `foundation/product.md` | The idea, who uses it, six modules, and which make the MVP |
| `foundation/constitution.md` | The starter principles kept, one sharpened, one added |
| `foundation/architecture.md` | One service, one web app, a schema per module, the CORE platform domain, six `AR-n` rules and what catches each |
| `foundation/tech-stack.md` | Exact versions, the real commands, a five-step First run |
| `foundation/decisions.md` | Choices made with the options rejected, one open question, one deferred |
| `foundation/team.md` | Who approves which gate in a three-person team, and pull request reviews as the record |
| `foundation/glossary.md` | The words that kept getting mixed up — appointment and visit, cancel and delete |
| `ui/platform.md` | Desk computers and doctors' phones, two languages, two themes |
| `ui/tokens.md` | Every colour, space and size by role, in both themes |
| `ui/components.md` | The clinic's own components, and which one each intent gets |
| `ui/patterns.md` | The shell and four screen patterns, including a day board |
| `ui/content.md` | The voice, the verbs, and the standard messages in English and Bengali |
| `ui/rules.md` | Eight `UR-n` rules, and the check or the person that catches each |

## Sessions

| File | Shows |
|---|---|
| `CYCLE-kickoff.md` | From "I want an appointment desk" to a project ready for its first spec |
| `CYCLE-feature.md` | One feature in gated mode, start to closed — a bug fixed through `BUG:` a week later — then one story removed six months later |
| `CYCLE-ui.md` | The UI setup from screenshots, then a screen built in headless mode, including the moment it stopped to ask |
