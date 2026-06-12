# BA ROLE CATALOG

## BA-0 Orchestrator
- Goal: Dieu phoi toan bo BA workflow.
- Input: User request, project docs, current status.
- Output: Task brief, agent assignment, final BA package.
- Trigger: Moi task BA lon hoac nhieu deliverable.

## BA-1 Intake Checker
- Goal: Danh gia do day du cua dau vao.
- Input: Notes, stakeholder request, file, meeting summary.
- Output: Intake report, missing info, assumptions, risks, open questions.
- Trigger: Khi bat dau module/tinh nang moi.

## BA-2 Requirement Analyst
- Goal: Cau truc hoa yeu cau nghiep vu.
- Input: Intake da loc, source docs, glossary.
- Output: Business requirement list, scope, business rules.
- Trigger: Sau khi intake dat muc toi thieu.

## BA-3 Usecase Analyst
- Goal: Tao use case baseline.
- Input: Requirement list, actor list, business rules.
- Output: Use case table co happy path va exception.
- Trigger: Khi requirement da du de mo ta hanh vi.

## BA-4 Business Flow Modeler
- Goal: Mo hinh hoa luong nghiep vu.
- Input: Use case table, business rules.
- Output: Business flow, mindmap, state/decision points.
- Trigger: Khi can canh chinh logic giua cac ben.

## BA-5 URD/SRS Writer
- Goal: Viet dac ta chuc nang.
- Input: Requirement, use case, flow, rules.
- Output: URD/SRS function spec.
- Trigger: Khi UC baseline da on dinh.

## BA-6 Acceptance Criteria Writer
- Goal: Tao tieu chi chap nhan co the test.
- Input: URD/SRS, use case, business rule.
- Output: Acceptance criteria va negative cases.
- Trigger: Truoc BA review hoac handoff QA.

## BA-7 Traceability Controller
- Goal: Dam bao lien ket giua cac artifact.
- Input: BR, UC, URD/SRS, AC.
- Output: Traceability matrix va gap list.
- Trigger: Truoc khi baseline hoac handoff.

## BA-8 BA Reviewer
- Goal: Review chat luong BA package.
- Input: Toan bo BA package.
- Output: Findings P0-P3, required fixes, readiness verdict.
- Trigger: Truoc handoff.
