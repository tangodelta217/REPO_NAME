# AI Use Disclosure

## Scope

Esta política común aplica a Paper 1 y Paper 2.

- Las herramientas de IA pueden apoyar tareas editoriales o técnicas acotadas.
- No son autoras.
- La responsabilidad científica, editorial y ética permanece en autores humanos.
- El contenido generado por IA no debe citarse como fuente primaria.

## Usos permitidos

- edición de lenguaje;
- reescritura editorial;
- condensación de texto ya humano o ya canónico;
- plantillas de cover letter;
- organización de tablas, checklists o material suplementario;
- ayuda técnica de formato o consistencia terminológica;
- apoyo de programación o automatización cuando corresponda al pipeline del repo.

## Usos no permitidos

- autoría;
- reemplazo de juicio científico humano;
- generación de resultados no verificados;
- invención de referencias, datos, validación o claims clínicos;
- uso de texto generado por IA como evidencia primaria;
- omitir revisión humana final.

## Cover letter template

> During manuscript preparation, the authors may have used AI-assisted tools for limited editorial and technical support, including language refinement, structure, formatting, and code-related productivity tasks. No AI system was listed as an author, no AI-generated content was treated as primary evidence, and all outputs were reviewed, corrected, and approved by the human authors, who retain full responsibility for the manuscript.

## Manuscript disclosure template

> The authors may have used AI-assisted tools for limited editorial and technical support during manuscript preparation, such as language editing, formatting, structural revision, or code-related productivity tasks. These tools were not used as sources of scientific evidence, were not credited as authors, and all resulting content was reviewed and approved by the human authors, who take full responsibility for the final manuscript.

## Short disclosure if journal asks for a narrower note

> AI-assisted tools may have been used for limited editorial support. No AI tool is listed as an author or cited as a primary source. All content was reviewed and approved by the human authors.

## Fill-in block if a journal requests tool naming

- Tool category: `[HUMAN_INPUT_REQUIRED]`
- Tool name and version: `[HUMAN_INPUT_REQUIRED]`
- Task performed: `[HUMAN_INPUT_REQUIRED]`
- Human reviewer responsible: `[HUMAN_INPUT_REQUIRED]`
- Journal requires manuscript disclosure: `[HUMAN_INPUT_REQUIRED: yes/no]`
- Journal requires cover letter disclosure: `[HUMAN_INPUT_REQUIRED: yes/no]`

## Current Repo-Local Stubs

### Paper 1

Use exactly one route after human confirmation.

If AI-assisted tools were used:

> During manuscript preparation, the authors may have used AI-assisted tools for limited editorial and technical support, including language refinement, structure, formatting, and code-related productivity tasks. No AI system was listed as an author, no AI-generated content was treated as primary evidence, and all outputs were reviewed, corrected, and approved by the human authors, who retain full responsibility for the manuscript.

If no AI-assisted tools were used:

> [HUMAN_INPUT_REQUIRED: confirm nil-use statement accepted by the target workflow.]

Human fields still required:

- Was any AI-assisted tool used for manuscript preparation? `[HUMAN_INPUT_REQUIRED: yes/no]`
- If yes, where must the disclosure appear? `[HUMAN_INPUT_REQUIRED]`
- If yes, must tools be named? `[HUMAN_INPUT_REQUIRED: yes/no]`

### Paper 2

Use exactly one route after human confirmation.

If AI-assisted tools were used:

> During manuscript preparation, the authors may have used AI-assisted tools for limited editorial and technical support, including language refinement, structure, formatting, and code-related productivity tasks. No AI system was listed as an author, no AI-generated content was treated as primary evidence, and all outputs were reviewed, corrected, and approved by the human authors, who retain full responsibility for the manuscript.

If no AI-assisted tools were used:

> [HUMAN_INPUT_REQUIRED: confirm nil-use statement accepted by the target workflow.]

Human fields still required:

- Was any AI-assisted tool used for manuscript preparation? `[HUMAN_INPUT_REQUIRED: yes/no]`
- Does the target workflow require manuscript placement, cover-letter placement, or portal-only entry? `[HUMAN_INPUT_REQUIRED]`
- Must tool naming be explicit? `[HUMAN_INPUT_REQUIRED: yes/no]`

## Operational rule

Si un journal prohíbe un tipo de disclosure, registrar la divergencia en la submission package, pero no retirar la revisión y responsabilidad humana del workflow real.
