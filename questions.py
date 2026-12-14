"""Checklist in plain words. Written for this prototype; NOT the text of ISO/IEC 42001.
Area references are approximate pointers for a consultant to verify against a licensed copy.
(id, area, ISO 42001 pointer, core?, question, evidence expected, fix)
"""
QUESTIONS = [
 ("Q01","Policy and roles","A.2",True,"Is there a written AI policy approved by management?","Policy document","Write a short AI policy and get management approval."),
 ("Q02","Policy and roles","A.3 / Clause 5",True,"Is there a named owner for each AI system?","Owner list or role description","Name one accountable owner per AI system."),
 ("Q03","Policy and roles","A.3",False,"Can staff report a concern about an AI system?","Reporting channel","Set up a simple channel to report AI concerns."),
 ("Q04","Inventory and resources","A.4",True,"Is there a list of all AI systems, models and tools in use?","AI inventory","Create an AI inventory and keep it updated."),
 ("Q05","Risk and impact","Clause 6",True,"Is a risk assessment done for each AI system?","Risk register","Assess and record the risks of each AI system."),
 ("Q06","Risk and impact","A.5",True,"Has the impact on affected people been assessed?","Impact assessment","Record who can be harmed, how, and the control."),
 ("Q07","Data","A.7",True,"Is it recorded where the data comes from and whether it may be used?","Data source record","Record data sources, permission and legal basis."),
 ("Q08","Data","A.7",False,"Is data quality checked before and during use?","Data quality checks","Define and run data quality checks."),
 ("Q09","Data","Security control (also ISO 27001)",True,"Is access to the data and the AI system limited to the right people?","Access list or role settings","Limit access by role and review it regularly."),
 ("Q10","AI life cycle","A.6",True,"Is the system tested against written pass criteria before release?","Test plan and results","Write pass criteria, test, and keep the results."),
 ("Q11","AI life cycle","A.6",True,"Is the system monitored after release?","Monitoring report or alerts","Monitor errors and drift, with a named reviewer."),
 ("Q12","AI life cycle","A.6",False,"Are system actions and decisions logged?","Sample log","Log inputs, outputs, approvals and changes."),
 ("Q13","AI life cycle","Clause 8 / A.6",False,"Are changes to models or prompts reviewed before release?","Change record","Add review and version control for changes."),
 ("Q14","Users and transparency","A.8",False,"Are users told when they are dealing with AI?","Screen text or notice","Tell users about the AI and its limits."),
 ("Q15","Users and transparency","A.8",True,"Is there an incident process for AI failures, including who to inform?","Incident plan","Write an AI incident and communication process."),
 ("Q16","Responsible use","A.9",True,"Can a person check, override or stop important AI decisions?","Approval step or log","Add human approval for high-impact actions."),
 ("Q17","Responsible use","A.9",False,"Is it written down what the system must not be used for?","Acceptable use statement","State the intended and prohibited uses."),
 ("Q18","Third parties","A.10",True,"Are AI vendors and model providers reviewed (data use, security)?","Vendor review","Review each provider's data terms and security."),
 ("Q19","Improvement","Clause 9",False,"Is there a regular internal audit or management review of AI?","Audit or meeting record","Schedule internal audit and management review."),
 ("Q20","Improvement","Clause 7",False,"Are staff trained on safe AI use?","Training record","Train staff and keep attendance records."),
]
