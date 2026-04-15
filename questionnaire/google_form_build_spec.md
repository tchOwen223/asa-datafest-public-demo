# DataFest Team Role Check-In

Build a simple, friendly Google Form for five-person DataFest role assignment.

## Goal

- capture role preferences without sounding formal or corporate
- collect a reusable 1-5 self-rating profile
- export a clean CSV for deterministic scoring

## Form Structure

### Intro

- Title: `DataFest Team Role Check-In`
- Description: `This helps us place everyone where they can contribute best during the competition.`
- Note: `Answer honestly. There is no perfect profile here.`
- Estimated time: `8-10 minutes`

### Section A. Quick context

- Your name
- Which tools are you comfortable using?
  - `R`
  - `Python`
  - `SQL`
  - `Excel`
  - `Google Sheets`
  - `Quarto`
  - `Canva`
  - `Git`
- Anything the team should know so it can plan around it?
  - timing
  - device limits
  - accessibility needs
  - other practical notes

### Section B. Technical self-ratings

- Intro text:
  - `How to use this form`
  - `Use the 1-5 scale honestly. 1 = low confidence / strongly disagree. 5 = high confidence / strongly agree.`
- Use a 1-5 linear scale
- Labels:
  - `1 = low confidence / strongly disagree`
  - `5 = high confidence / strongly agree`
- Questions:
  - `T1` I can jump into messy data, clean it up, and join tables reliably.
  - `T2` I can spot missing data, duplicates, or weird values quickly.
  - `T3` I can write analysis code or notebooks that stay usable under time pressure.
  - `T4` I can come up with useful hypotheses even when the context is still fuzzy.
  - `T5` I can tell which findings matter and which ones are probably just noise.
  - `T6` I can use simple checks or statistics to support a claim.
  - `T7` I can pick a chart type that matches the point.
  - `T8` I can turn a rough chart into something much clearer and more convincing.
  - `T9` I can write chart titles and captions that clearly say the takeaway.
  - `T10` I can explain analysis clearly to teammates or judges who are less technical.
  - `T11` I can present live and stay calm during follow-up questions.
  - `T12` I can keep tasks, deadlines, and dependencies organized for a small team.

### Section C. Work style and pressure profile

- Intro text:
  - `How to use this form`
  - `Use the 1-5 scale honestly. 1 = low confidence / strongly disagree. 5 = high confidence / strongly agree.`
- Use the same 1-5 linear scale
- Questions:
  - `B1` I stay useful even when the plan changes suddenly.
  - `B2` I work well even when the problem is still a bit vague.
  - `B3` I notice small inconsistencies and details that others may miss.
  - `B4` I can get through tedious but important work without dropping quality.
  - `B5` I ask for help early instead of sitting on a problem.
  - `B6` I can push back on a weak idea without making things weird.
  - `B7` I listen well and build on other people's ideas.
  - `B8` I like coordinating people and helping unblock work.
  - `B9` I am okay making decisions before we have every answer.
  - `B10` I bounce back quickly when an idea does not work out.
  - `B11` I like long stretches of focused work.
  - `B12` I stay respectful and constructive when people disagree.

### Section D. Role preference

- Role I would most like to take
- Role I would also be happy to take
- Role I would rather not own
- Role I can help with if needed

Use these role labels:
- `Team Lead and Coordinator`
- `Data Cleaning and Quality Check`
- `Insight Finding and Data Exploration`
- `Charts and Storytelling`
- `Presentation and Delivery`

## Response Export Rules

- Keep exported column names stable.
- Preserve the question codes `T1-T12` and `B1-B12`.
- Export one teammate per row.
- Use numeric values only for rating questions.
