Problem: Parents miss school permission-slip, field-trip, and health-form deadlines because the papers live in backpacks and the reminders live in scattered emails, so kids get left behind on trips and forms go unsigned. Example: Maya's daughter's zoo field-trip slip is due Friday, but it's crumpled in a backpack pocket and the teacher's email went to spam, so Maya misses the deadline and her daughter stays at school while the class goes to the zoo.

Who: Parents and guardians of elementary and middle school kids who juggle multiple children's school paperwork.

Today: They cope by printing papers, pinning them to fridges, scanning inboxes for "permission slip" subject lines, and relying on memory — which hurts because deadlines overlap across kids, papers get lost, and there is no single due-date checklist or reminder.

Alternatives: PowerSchool and similar parent portals track grades/attendance but rarely include per-form due-date reminders or CSV export of a family's paperwork; generic to-do apps (Todoist, Google Tasks) can list reminders but have no concept of "child," "form type," or "signed/not signed" status and no local JSON storage.

Why this wins: A local-first Python CLI stores every form per child in JSON, tracks signed status and due dates, prints due-date reminders, and exports CSV — with no accounts, no cloud, and no personal data leaving the machine.

VERDICT: BUILD
