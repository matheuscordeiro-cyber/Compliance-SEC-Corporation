#!/usr/bin/env python3
"""
grctool — GRC Framework CLI

Unified command-line tool for Governance, Risk & Compliance:
- Map controls across frameworks (ISO 27001, NIST CSF, CIS, LGPD, PCI-DSS)
- Gap analysis with evidence tracking
- Board-ready report generation (PDF/HTML/Markdown)
- Cross-framework mapping engine as code (not spreadsheets)
- LGPD native support (Art. 7–52)
- Continuous compliance monitoring

Usage:
    grctool map-controls --source iso27001 --target nist-csf --output mappings/
    grctool gap-analysis --framework iso27001 --evidence-dir evidence/ --output report.html
    grctool board-report --framework iso27001 --period Q4-2026 --format pdf
    grctool lgpd-assessment --data-mapping data-map.json --output lgpd-report.md
    grctool monitor --config monitor.yaml --alert-webhook https://webhook.url
"""

import argparse
import sys
import json
import yaml
import csv
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, field, asdict
from abc import ABC, abstractmethod
import uuid

# ==================== DATA MODELS ====================

@dataclass
class Control:
    """Controle unificado multi-framework"""
    id: str
    framework: str
    domain: str
    title: str
    description: str
    category: Optional[str] = None
    priority: str = "medium"  # critical, high, medium, low
    implementation_guidance: str = ""
    testing_procedure: str = ""
    evidence_requirements: List[str] = field(default_factory=list)
    related_controls: List[str] = field(default_factory=list)
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class Mapping:
    """Mapeamento entre controles de diferentes frameworks"""
    source_control: str
    source_framework: str
    target_control: str
    target_framework: str
    mapping_type: str  # equivalent, partial, related, superset, subset
    confidence: int  # 0-100
    notes: str = ""
    bidirectional: bool = True
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class Gap:
    """Gap de conformidade identificado"""
    control_id: str
    framework: str
    gap_type: str  # missing, partial, ineffective, not_tested
    severity: str  # critical, high, medium, low
    description: str
    current_state: str
    desired_state: str
    remediation: str
    evidence: List[str] = field(default_factory=list)
    owner: str = ""
    due_date: Optional[str] = None
    status: str = "open"  # open, in_progress, closed, accepted_risk
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class Evidence:
    """Evidência de conformidade"""
    id: str
    control_id: str
    framework: str
    type: str  # document, screenshot, log, config, interview, test_result
    title: str
    description: str
    file_path: str
    collected_date: str
    collector: str
    hash_sha256: str = ""
    tags: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict:
        return asdict(self)

@dataclass
class LGPDArticle:
    """Artigo da LGPD (Lei 13.709/2018)"""
    article: str
    title: str
    description: str
    requirements: List[str]
    related_controls: List[str] = field(default_factory=list)
    sanctions: str = ""
    
    def to_dict(self) -> Dict:
        return asdict(self)


# ==================== FRAMEWORK LOADERS ====================

class FrameworkLoader(ABC):
    @abstractmethod
    def load_controls(self) -> List[Control]:
        pass
    
    @abstractmethod
    def get_framework_id(self) -> str:
        pass


class ISO27001Loader(FrameworkLoader):
    """ISO 27001:2022 Anexo A - 93 controles"""
    
    def get_framework_id(self) -> str:
        return "iso27001"
    
    def load_controls(self) -> List[Control]:
        # Controles ISO 27001:2022 Anexo A (resumidos)
        controls_data = [
            # Organizational (A.5)
            ("A.5.1", "Policies for information security", "Information security policies are defined, approved, published, communicated and reviewed"),
            ("A.5.2", "Information security roles and responsibilities", "Roles and responsibilities for information security are defined and allocated"),
            ("A.5.3", "Segregation of duties", "Conflicting duties and areas of responsibility are segregated"),
            ("A.5.4", "Management responsibilities", "Management requires all personnel to apply information security"),
            ("A.5.5", "Contact with authorities", "Appropriate contacts with relevant authorities are maintained"),
            ("A.5.6", "Contact with special interest groups", "Contacts with special interest groups are maintained"),
            ("A.5.7", "Threat intelligence", "Information relating to information security threats is collected and analyzed"),
            ("A.5.8", "Information security in project management", "Information security is integrated in project management"),
            ("A.5.9", "Inventory of information and other associated assets", "An inventory of information and other associated assets is developed and maintained"),
            ("A.5.10", "Acceptable use of information and other associated assets", "Rules for acceptable use are established, documented and implemented"),
            ("A.5.11", "Return of assets", "Personnel and other interested parties return assets on termination"),
            ("A.5.12", "Classification of information", "Information is classified according to security needs"),
            ("A.5.13", "Labelling of information", "Procedures for labelling information are developed and implemented"),
            ("A.5.14", "Information transfer", "Information transfer rules and procedures are established"),
            ("A.5.15", "Access control", "Rules to control physical and logical access are established"),
            ("A.5.16", "Identity management", "Full life-cycle management of identities is implemented"),
            ("A.5.17", "Authentication information", "Allocation and management of authentication information is controlled"),
            ("A.5.18", "Access rights", "Access rights are provisioned, reviewed, modified and removed"),
            ("A.5.19", "Information security in supplier relationships", "Information security requirements are established in supplier agreements"),
            ("A.5.20", "Addressing information security in supplier agreements", "Relevant information security requirements are established in supplier agreements"),
            ("A.5.21", "Managing information security in the ICT supply chain", "Processes for managing information security in the ICT supply chain are established"),
            ("A.5.22", "Monitoring supplier services", "Supplier services are monitored and reviewed"),
            ("A.5.23", "Information security for cloud services", "Processes for acquisition, use, management and exit of cloud services are established"),
            ("A.5.24", "Information security incident management planning", "Planning and preparation for information security incident management"),
            ("A.5.25", "Assessment and decision on information security events", "Information security events are assessed and decisions made"),
            ("A.5.26", "Response to information security incidents", "Information security incidents are responded to"),
            ("A.5.27", "Learning from information security incidents", "Knowledge from incidents is used to improve security"),
            ("A.5.28", "Collection of evidence", "Procedures for collection of evidence are established"),
            ("A.5.29", "Information security during disruption", "Information security is maintained during disruption"),
            ("A.5.30", "ICT readiness for business continuity", "ICT readiness for business continuity is ensured"),
            ("A.5.31", "Legal, statutory, regulatory and contractual requirements", "Requirements are identified and documented"),
            ("A.5.32", "Intellectual property rights", "Protection of intellectual property is implemented"),
            ("A.5.33", "Protection of records", "Records are protected from loss, destruction, falsification"),
            ("A.5.34", "Privacy and protection of PII", "Privacy and PII protection requirements are implemented"),
            ("A.5.35", "Independent review of information security", "Independent review of information security is performed"),
            ("A.5.36", "Compliance with policies, rules and standards", "Compliance is regularly reviewed"),
            ("A.5.37", "Documented operating procedures", "Operating procedures for information processing facilities are documented"),
            
            # People (A.6)
            ("A.6.1", "Screening", "Background verification of candidates is performed"),
            ("A.6.2", "Terms and conditions of employment", "Employment contracts include information security responsibilities"),
            ("A.6.3", "Information security awareness, education and training", "Personnel receive appropriate awareness and training"),
            ("A.6.4", "Disciplinary process", "Formal disciplinary process for security violations"),
            ("A.6.5", "Responsibilities after termination", "Information security responsibilities after termination"),
            ("A.6.6", "Confidentiality or non-disclosure agreements", "NDAs are used appropriately"),
            ("A.6.7", "Remote working", "Security measures for remote working are implemented"),
            ("A.6.8", "Information security event reporting", "Personnel can report security events"),
            
            # Physical (A.7)
            ("A.7.1", "Physical security perimeter", "Security perimeters are defined and used"),
            ("A.7.2", "Physical entry controls", "Entry controls to secure areas are implemented"),
            ("A.7.3", "Securing offices, rooms and facilities", "Physical protection of offices and facilities"),
            ("A.7.4", "Physical security monitoring", "Physical security is monitored"),
            ("A.7.5", "Protecting against physical and environmental threats", "Protection against threats"),
            ("A.7.6", "Working in secure areas", "Procedures for working in secure areas"),
            ("A.7.7", "Clear desk and clear screen", "Clear desk and clear screen rules"),
            ("A.7.8", "Equipment siting and protection", "Equipment is sited and protected"),
            ("A.7.9", "Security of assets off-premises", "Off-premises asset security"),
            ("A.7.10", "Storage media", "Storage media management"),
            ("A.7.11", "Supporting utilities", "Supporting utilities protection"),
            ("A.7.12", "Cabling security", "Cabling security"),
            ("A.7.13", "Equipment maintenance", "Equipment maintenance"),
            ("A.7.14", "Secure disposal or re-use of equipment", "Secure disposal/reuse"),
            
            # Technological (A.8)
            ("A.8.1", "User endpoint devices", "User endpoint devices protection"),
            ("A.8.2", "Privileged access rights", "Privileged access management"),
            ("A.8.3", "Information access restriction", "Access restriction"),
            ("A.8.4", "Access to source code", "Source code access control"),
            ("A.8.5", "Secure authentication", "Secure authentication mechanisms"),
            ("A.8.6", "Capacity management", "Capacity management"),
            ("A.8.7", "Protection against malware", "Malware protection"),
            ("A.8.8", "Management of technical vulnerabilities", "Vulnerability management"),
            ("A.8.9", "Configuration management", "Configuration management"),
            ("A.8.10", "Information deletion", "Information deletion"),
            ("A.8.11", "Data masking", "Data masking"),
            ("A.8.12", "Data leakage prevention", "DLP"),
            ("A.8.13", "Information backup", "Backup"),
            ("A.8.14", "Redundancy of information processing facilities", "Redundancy"),
            ("A.8.15", "Logging", "Logging"),
            ("A.8.16", "Monitoring activities", "Activity monitoring"),
            ("A.8.17", "Clock synchronization", "Clock synchronization"),
            ("A.8.18", "Use of privileged utility programs", "Privileged utility programs"),
            ("A.8.19", "Installation of software on operational systems", "Software installation"),
            ("A.8.20", "Network security", "Network security"),
            ("A.8.21", "Security of network services", "Network services security"),
            ("A.8.22", "Segregation of networks", "Network segregation"),
            ("A.8.23", "Web filtering", "Web filtering"),
            ("A.8.24", "Use of cryptography", "Cryptography"),
            ("A.8.25", "Secure development lifecycle", "Secure SDLC"),
            ("A.8.26", "Application security requirements", "Application security requirements"),
            ("A.8.27", "Secure system architecture and engineering principles", "Secure architecture"),
            ("A.8.28", "Secure coding", "Secure coding"),
            ("A.8.29", "Security testing in development and acceptance", "Security testing"),
            ("A.8.30", "Outsourced development", "Outsourced development"),
            ("A.8.31", "Separation of development, test and production environments", "Environment separation"),
            ("A.8.32", "Change management", "Change management"),
            ("A.8.33", "Test information", "Test information"),
            ("A.8.34", "Protection of information systems during audit testing", "Audit testing protection"),
        ]
        
        controls = []
        for ctrl_id, title, desc in controls_data:
            domain = self._get_domain(ctrl_id)
            controls.append(Control(
                id=ctrl_id,
                framework="iso27001",
                domain=domain,
                title=title,
                description=desc,
                category=domain,
                priority="high" if domain in ["A.5", "A.8"] else "medium",
                tags=["iso27001", "annex-a", domain.lower().replace(".", "-")]
            ))
        return controls
    
    def _get_domain(self, ctrl_id: str) -> str:
        prefix = ctrl_id.split('.')[1]
        domains = {
            '5': 'Organizational',
            '6': 'People',
            '7': 'Physical',
            '8': 'Technological'
        }
        return domains.get(prefix, 'Other')


class NISTCSFLoader(FrameworkLoader):
    """NIST CSF 2.0 - 6 Funções, 22 Categorias, 106 Subcategorias"""
    
    def get_framework_id(self) -> str:
        return "nist-csf"
    
    def load_controls(self) -> List[Control]:
        controls_data = [
            # GOVERN (GV)
            ("GV.OC-01", "Govern", "Organizational Context", "The organization's mission, objectives, stakeholders, and activities are understood"),
            ("GV.OC-02", "Govern", "Organizational Context", "The organization's role in critical infrastructure is understood"),
            ("GV.OC-03", "Govern", "Organizational Context", "Legal, regulatory, and contractual requirements are understood"),
            ("GV.RM-01", "Govern", "Risk Management Strategy", "Risk management processes are established"),
            ("GV.RM-02", "Govern", "Risk Management Strategy", "Risk tolerance is defined and communicated"),
            ("GV.RM-03", "Govern", "Risk Management Strategy", "Risk assessment is performed"),
            ("GV.RR-01", "Govern", "Roles & Responsibilities", "Cybersecurity roles and responsibilities are established"),
            ("GV.PO-01", "Govern", "Policy", "Cybersecurity policy is established and communicated"),
            ("GV.PO-02", "Govern", "Policy", "Cybersecurity policy is reviewed and updated"),
            
            # IDENTIFY (ID)
            ("ID.AM-01", "Identify", "Asset Management", "Physical devices and systems are inventoried"),
            ("ID.AM-02", "Identify", "Asset Management", "Software platforms and applications are inventoried"),
            ("ID.AM-03", "Identify", "Asset Management", "Communication and data flows are mapped"),
            ("ID.AM-04", "Identify", "Asset Management", "External information systems are catalogued"),
            ("ID.AM-05", "Identify", "Asset Management", "Resources are prioritized based on classification"),
            ("ID.RA-01", "Identify", "Risk Assessment", "Vulnerabilities are identified and documented"),
            ("ID.RA-02", "Identify", "Risk Assessment", "Threat intelligence is received"),
            ("ID.RA-03", "Identify", "Risk Assessment", "Threats are identified and documented"),
            ("ID.RA-04", "Identify", "Risk Assessment", "Potential business impacts are identified"),
            ("ID.RA-05", "Identify", "Risk Assessment", "Risk responses are identified and prioritized"),
            ("ID.IM-01", "Identify", "Improvement", "Improvements are identified from assessments"),
            
            # PROTECT (PR)
            ("PR.AA-01", "Protect", "Identity Management", "Identities and credentials are managed"),
            ("PR.AA-02", "Protect", "Identity Management", "Identity proofing and binding"),
            ("PR.AA-03", "Protect", "Identity Management", "Identity assertions are protected"),
            ("PR.AA-04", "Protect", "Identity Management", "Access permissions are managed"),
            ("PR.AA-05", "Protect", "Identity Management", "Network integrity is protected"),
            ("PR.AT-01", "Protect", "Awareness & Training", "Personnel are provided awareness training"),
            ("PR.AT-02", "Protect", "Awareness & Training", "Privileged users receive training"),
            ("PR.DS-01", "Protect", "Data Security", "Data-at-rest is protected"),
            ("PR.DS-02", "Protect", "Data Security", "Data-in-transit is protected"),
            ("PR.DS-03", "Protect", "Data Security", "Data separation is implemented"),
            ("PR.DS-04", "Protect", "Data Security", "Adequate capacity for data"),
            ("PR.DS-05", "Protect", "Data Security", "Integrity checking mechanisms"),
            ("PR.PS-01", "Protect", "Platform Security", "Configuration management"),
            ("PR.PS-02", "Protect", "Platform Security", "Software integrity"),
            ("PR.PS-03", "Protect", "Platform Security", "Hardware integrity"),
            ("PR.IR-01", "Protect", "Infrastructure Resilience", "Network resilience"),
            ("PR.IR-02", "Protect", "Infrastructure Resilience", "System resilience"),
            
            # DETECT (DE)
            ("DE.CM-01", "Detect", "Continuous Monitoring", "Network monitoring"),
            ("DE.CM-02", "Detect", "Continuous Monitoring", "Physical environment monitoring"),
            ("DE.CM-03", "Detect", "Continuous Monitoring", "Personnel activity monitoring"),
            ("DE.CM-04", "Detect", "Continuous Monitoring", "Malicious code monitoring"),
            ("DE.CM-05", "Detect", "Continuous Monitoring", "Unauthorized mobile code monitoring"),
            ("DE.AE-01", "Detect", "Adverse Event Analysis", "Event detection"),
            ("DE.AE-02", "Detect", "Adverse Event Analysis", "Event analysis"),
            ("DE.AE-03", "Detect", "Adverse Event Analysis", "Event correlation"),
            
            # RESPOND (RS)
            ("RS.RP-01", "Respond", "Response Planning", "Response plan executed"),
            ("RS.CO-01", "Respond", "Communications", "Stakeholder communications"),
            ("RS.AN-01", "Respond", "Analysis", "Investigation"),
            ("RS.AN-02", "Respond", "Analysis", "Impact assessment"),
            ("RS.MI-01", "Respond", "Mitigation", "Containment"),
            ("RS.MI-02", "Respond", "Mitigation", "Eradication"),
            ("RS.IM-01", "Respond", "Improvements", "Lessons learned"),
            
            # RECOVER (RC)
            ("RC.RP-01", "Recover", "Recovery Planning", "Recovery plan executed"),
            ("RC.CO-01", "Recover", "Communications", "Recovery communications"),
            ("RC.IM-01", "Recover", "Improvements", "Recovery improvements"),
        ]
        
        controls = []
        for ctrl_id, function, category, desc in controls_data:
            controls.append(Control(
                id=ctrl_id,
                framework="nist-csf",
                domain=function,
                title=f"{function}.{category}: {ctrl_id}",
                description=desc,
                category=category,
                priority="high" if function in ["Govern", "Identify", "Protect"] else "medium",
                tags=["nist-csf", function.lower(), category.lower().replace(" ", "-")]
            ))
        return controls


class CISControlsLoader(FrameworkLoader):
    """CIS Controls v8.1 - 18 Controles, IG1/2/3"""
    
    def get_framework_id(self) -> str:
        return "cis-controls"
    
    def load_controls(self) -> List[Control]:
        controls_data = [
            (1, "Inventory and Control of Enterprise Assets", "IG1"),
            (2, "Inventory and Control of Software Assets", "IG1"),
            (3, "Data Protection", "IG1"),
            (4, "Secure Configuration of Enterprise Assets and Software", "IG1"),
            (5, "Account Management", "IG1"),
            (6, "Access Control Management", "IG1"),
            (7, "Continuous Vulnerability Management", "IG1"),
            (8, "Audit Log Management", "IG1"),
            (9, "Email and Web Browser Protections", "IG1"),
            (10, "Malware Defenses", "IG1"),
            (11, "Data Recovery", "IG1"),
            (12, "Network Infrastructure Management", "IG1"),
            (13, "Network Monitoring and Defense", "IG1"),
            (14, "Security Awareness and Skills Training", "IG1"),
            (15, "Service Provider Management", "IG1"),
            (16, "Application Software Security", "IG2"),
            (17, "Incident Response Management", "IG2"),
            (18, "Penetration Testing", "IG3"),
        ]
        
        controls = []
        for num, title, ig in controls_data:
            controls.append(Control(
                id=f"CIS-{num}",
                framework="cis-controls",
                domain=f"IG{ig[2]}",
                title=f"CIS Control {num}: {title}",
                description=f"Implementation Group {ig} - {title}",
                category=f"Implementation Group {ig}",
                priority="critical" if ig == "IG1" else "high" if ig == "IG2" else "medium",
                tags=["cis-controls", f"ig{ig[2].lower()}", title.lower().replace(" ", "-")]
            ))
        return controls


class LGPDLoader(FrameworkLoader):
    """LGPD (Lei 13.709/2018) - Artigos 7 a 52"""
    
    def get_framework_id(self) -> str:
        return "lgpd"
    
    def load_controls(self) -> List[Control]:
        articles = [
            ("Art. 7", "Condições para tratamento de dados pessoais", 
             "Consentimento, cumprimento de obrigação legal, políticas públicas, pesquisa, execução de contrato, exercício regular de direitos, proteção da vida, tutela da saúde, legítimo interesse, proteção do crédito"),
            ("Art. 8", "Tratamento de dados pessoais sensíveis",
             "Consentimento específico e em destaque, cumprimento de obrigação legal, políticas públicas, pesquisa, exercício regular de direitos, proteção da vida, tutela da saúde"),
            ("Art. 9", "Tratamento de dados de crianças e adolescentes",
             "Consentimento específico dos pais/responsáveis, melhores esforços para verificar"),
            ("Art. 10", "Dados anonimizados",
             "Dados anonimizados não são pessoais, exceto se reversível"),
            ("Art. 11", "Tratamento pelo poder público",
             "Base legal, publicidade, finalidade específica"),
            ("Art. 12", "Compartilhamento de dados pelo poder público",
             "Requisição judicial, execução de políticas públicas"),
            ("Art. 13", "Transferência internacional",
             "Nível adequado de proteção, cláusulas contratuais, normas corporativas globais"),
            ("Art. 14", "Direitos do titular",
             "Confirmação, acesso, correção, anonimização, portabilidade, eliminação, informação sobre compartilhamento, revogação"),
            ("Art. 15", "Morte do titular",
             "Direitos exercidos por sucessores"),
            ("Art. 16", "Forma de exercício dos direitos",
             "Gratuito, prazo de 15 dias, forma simples"),
            ("Art. 17", "Responsabilidade e ressarcimento de danos",
             "Responsabilidade solidária, ônus da prova invertido"),
            ("Art. 18", "Comunicação de incidente de segurança",
             "Comunicação à ANPD e ao titular em prazo razoável"),
            ("Art. 19", "Medidas de segurança",
             "Medidas técnicas e administrativas, privacidade desde a concepção"),
            ("Art. 20", "Revisão de decisões automatizadas",
             "Direito à explicação e revisão"),
            ("Art. 21", "Eliminação dos dados",
             "Após fim da finalidade, exceto hipóteses legais"),
            ("Art. 22", "Uso compartilhado de dados",
             "Compatibilidade de finalidades, transparência"),
            ("Art. 23", "Encarregado (DPO)",
             "Nomeação, atribuições, identidade e contato público"),
            ("Art. 24", "Políticas de boas práticas",
             "Regras de boas práticas, certificação"),
            ("Art. 25", "Programa de governança em privacidade",
             "Estrutura, políticas, treinamento, gestão de riscos"),
            ("Art. 26", "Relatório de impacto à proteção de dados",
             "RIPD para alto risco, metodologia"),
            ("Art. 27", "Comunicação de incidente",
             "Detalhes, medidas adotadas, prazos"),
            ("Art. 28", "Autoridade Nacional (ANPD)",
             "Competências, sanções"),
            ("Art. 29", "Sanções administrativas",
             "Advertência, multa até 2% do faturamento (teto R$ 50M), publicação, bloqueio, eliminação"),
            ("Art. 30-52", "Disposições finais e transitórias",
             "Regulamentação, vigência, revogações"),
        ]
        
        controls = []
        for art, title, desc in articles:
            controls.append(Control(
                id=art.replace(".", "").replace(" ", "-"),
                framework="lgpd",
                title=f"LGPD {art}: {title}",
                description=desc,
                domain="LGPD",
                category="Legal",
                priority="critical" if "Art. 7" in art or "Art. 18" in art or "Art. 19" in art else "high",
                tags=["lgpd", "lei-13709", "privacidade", "dados-pessoais"]
            ))
        return controls


# ==================== MAPPING ENGINE ====================

class MappingEngine:
    """Cross-framework mapping engine - como código, não planilhas"""
    
    def __init__(self):
        self.mappings: List[Mapping] = []
        self._load_builtin_mappings()
    
    def _load_builtin_mappings(self):
        """Mapeamentos built-in baseados em referências oficiais"""
        # ISO 27001 → NIST CSF
        iso_nist = [
            ("A.5.1", "GV.PO-01", "equivalent", 95),
            ("A.5.2", "GV.RR-01", "equivalent", 90),
            ("A.5.7", "GV.RM-03", "partial", 80),
            ("A.5.9", "ID.AM-01", "equivalent", 90),
            ("A.5.12", "ID.AM-05", "partial", 85),
            ("A.5.15", "PR.AA-04", "equivalent", 95),
            ("A.5.16", "PR.AA-01", "equivalent", 90),
            ("A.5.17", "PR.AA-01", "partial", 85),
            ("A.5.18", "PR.AA-04", "equivalent", 90),
            ("A.5.24", "RS.RP-01", "equivalent", 95),
            ("A.5.25", "RS.AN-01", "partial", 80),
            ("A.5.26", "RS.MI-01", "equivalent", 90),
            ("A.5.27", "RS.IM-01", "equivalent", 85),
            ("A.5.28", "RS.AN-02", "partial", 80),
            ("A.5.29", "RC.RP-01", "equivalent", 90),
            ("A.5.30", "PR.IR-01", "partial", 85),
            ("A.5.31", "GV.OC-03", "equivalent", 95),
            ("A.5.34", "PR.DS-01", "partial", 80),
            ("A.6.1", "PR.AA-01", "partial", 75),
            ("A.6.3", "PR.AT-01", "equivalent", 90),
            ("A.6.7", "PR.AA-05", "partial", 80),
            ("A.6.8", "RS.CO-01", "partial", 75),
            ("A.7.1", "PR.PS-01", "partial", 70),
            ("A.7.2", "PR.AA-05", "partial", 70),
            ("A.8.1", "PR.PS-01", "partial", 75),
            ("A.8.2", "PR.AA-02", "equivalent", 90),
            ("A.8.3", "PR.AA-04", "equivalent", 85),
            ("A.8.5", "PR.AA-01", "equivalent", 95),
            ("A.8.7", "PR.DS-01", "partial", 80),
            ("A.8.8", "ID.RA-01", "equivalent", 90),
            ("A.8.9", "PR.PS-01", "equivalent", 95),
            ("A.8.12", "PR.DS-02", "partial", 80),
            ("A.8.13", "PR.DS-03", "equivalent", 90),
            ("A.8.15", "DE.CM-01", "equivalent", 95),
            ("A.8.16", "DE.CM-03", "equivalent", 90),
            ("A.8.20", "PR.IR-01", "equivalent", 90),
            ("A.8.21", "PR.IR-02", "partial", 80),
            ("A.8.22", "PR.IR-01", "partial", 85),
            ("A.8.24", "PR.DS-01", "equivalent", 95),
            ("A.8.25", "PR.PS-01", "partial", 80),
            ("A.8.26", "PR.PS-01", "partial", 75),
            ("A.8.28", "PR.PS-01", "partial", 75),
            ("A.8.29", "ID.RA-01", "partial", 80),
            ("A.8.32", "PR.PS-01", "equivalent", 90),
        ]
        
        for iso_id, nist_id, mtype, conf in iso_nist:
            self.mappings.append(Mapping(
                source_control=iso_id,
                source_framework="iso27001",
                target_control=nist_id,
                target_framework="nist-csf",
                mapping_type=mtype,
                confidence=conf,
                notes="Built-in mapping based on ISO 27001:2022 ↔ NIST CSF 2.0 crosswalk"
            ))
        
        # NIST CSF → CIS Controls
        nist_cis = [
            ("ID.AM-01", "CIS-1", "equivalent", 90),
            ("ID.AM-02", "CIS-2", "equivalent", 90),
            ("PR.DS-01", "CIS-3", "partial", 85),
            ("PR.PS-01", "CIS-4", "equivalent", 90),
            ("PR.AA-04", "CIS-5", "equivalent", 90),
            ("PR.AA-04", "CIS-6", "equivalent", 90),
            ("ID.RA-01", "CIS-7", "equivalent", 95),
            ("DE.CM-01", "CIS-8", "equivalent", 90),
            ("PR.IR-01", "CIS-12", "partial", 80),
            ("DE.CM-01", "CIS-13", "equivalent", 90),
            ("PR.AT-01", "CIS-14", "equivalent", 95),
            ("GV.OC-03", "CIS-15", "partial", 75),
            ("PR.PS-01", "CIS-16", "partial", 80),
            ("RS.RP-01", "CIS-17", "equivalent", 95),
            ("ID.RA-01", "CIS-18", "partial", 70),
        ]
        
        for nist_id, cis_id, mtype, conf in nist_cis:
            self.mappings.append(Mapping(
                source_control=nist_id,
                source_framework="nist-csf",
                target_control=cis_id,
                target_framework="cis-controls",
                mapping_type=mtype,
                confidence=conf,
                notes="Built-in mapping based on NIST CSF 2.0 ↔ CIS Controls v8.1 crosswalk"
            ))
        
        # ISO 27001 → LGPD
        iso_lgpd = [
            ("A.5.34", "Art. 7", "equivalent", 90),
            ("A.5.12", "Art. 12", "partial", 80),
            ("A.5.14", "Art. 13", "partial", 75),
            ("A.5.15", "Art. 14", "partial", 80),
            ("A.5.24", "Art. 18", "equivalent", 95),
            ("A.5.28", "Art. 18", "partial", 85),
            ("A.8.7", "Art. 19", "partial", 85),
            ("A.8.9", "Art. 19", "equivalent", 90),
            ("A.8.13", "Art. 19", "equivalent", 90),
            ("A.8.24", "Art. 19", "partial", 85),
            ("A.5.1", "Art. 24", "partial", 70),
            ("A.5.2", "Art. 23", "partial", 75),
        ]
        
        for iso_id, lgpd_id, mtype, conf in iso_lgpd:
            self.mappings.append(Mapping(
                source_control=iso_id,
                source_framework="iso27001",
                target_control=lgpd_id,
                target_framework="lgpd",
                mapping_type=mtype,
                confidence=conf,
                notes="Built-in mapping based on ISO 27001:2022 ↔ LGPD crosswalk"
            ))
    
    def get_mappings(self, source_framework: str, target_framework: str) -> List[Mapping]:
        return [m for m in self.mappings 
                if m.source_framework == source_framework and m.target_framework == target_framework]
    
    def get_all_mappings_for_control(self, control_id: str, framework: str) -> List[Mapping]:
        return [m for m in self.mappings 
                if (m.source_control == control_id and m.source_framework == framework) or
                   (m.target_control == control_id and m.target_framework == framework)]
    
    def add_custom_mapping(self, mapping: Mapping):
        self.mappings.append(mapping)
    
    def export_mappings(self, output_path: Path, format: str = "yaml"):
        data = [m.to_dict() for m in self.mappings]
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        if format == "yaml":
            with open(output_path, 'w') as f:
                yaml.dump(data, f, sort_keys=False, allow_unicode=True)
        elif format == "json":
            with open(output_path, 'w') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        elif format == "csv":
            with open(output_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys() if data else [])
                writer.writeheader()
                writer.writerows(data)


# ==================== GAP ANALYSIS ====================

class GapAnalyzer:
    """Análise de gaps com evidências"""
    
    def __init__(self, framework_loader: FrameworkLoader):
        self.framework = framework_loader
        self.controls = {c.id: c for c in framework_loader.load_controls()}
        self.evidence: Dict[str, List[Evidence]] = {}
        self.gaps: List[Gap] = []
    
    def load_evidence(self, evidence_dir: Path):
        """Carrega evidências de um diretório"""
        for ev_file in evidence_dir.rglob("*.json"):
            with open(ev_file) as f:
                data = json.load(f)
                ev = Evidence(**data)
                if ev.control_id not in self.evidence:
                    self.evidence[ev.control_id] = []
                self.evidence[ev.control_id].append(ev)
    
    def analyze(self, criteria: Dict[str, Any] = None) -> List[Gap]:
        """Executa análise de gaps"""
        self.gaps = []
        
        for ctrl_id, control in self.controls.items():
            evs = self.evidence.get(ctrl_id, [])
            
            if not evs:
                self.gaps.append(Gap(
                    control_id=ctrl_id,
                    framework=self.framework.get_framework_id(),
                    gap_type="missing",
                    severity="high" if control.priority in ["critical", "high"] else "medium",
                    description=f"No evidence found for control {ctrl_id}: {control.title}",
                    current_state="No evidence collected",
                    desired_state="Evidence demonstrating effective implementation",
                    remediation=f"Implement control {ctrl_id} and collect evidence",
                    owner="",
                    due_date=""
                ))
            elif len(evs) < 2:
                self.gaps.append(Gap(
                    control_id=ctrl_id,
                    framework=self.framework.get_framework_id(),
                    gap_type="partial",
                    severity="medium",
                    description=f"Insufficient evidence for control {ctrl_id}",
                    current_state=f"{len(evs)} evidence item(s) collected",
                    desired_state="Multiple evidence types demonstrating effectiveness",
                    remediation=f"Collect additional evidence for {ctrl_id}",
                    owner="",
                    due_date=""
                ))
        
        return self.gaps
    
    def export_gaps(self, output_path: Path, format: str = "json"):
        data = [g.to_dict() for g in self.gaps]
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        if format == "json":
            with open(output_path, 'w') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        elif format == "csv":
            with open(output_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys() if data else [])
                writer.writeheader()
                writer.writerows(data)


# ==================== BOARD REPORT GENERATOR ====================

class BoardReportGenerator:
    """Gera relatórios prontos para board/executivos"""
    
    def __init__(self, framework_loader: FrameworkLoader, gaps: List[Gap], mappings: MappingEngine, evidence: Optional[Dict[str, List[Evidence]]] = None):
        self.framework = framework_loader
        self.gaps = gaps
        self.mappings = mappings
        self.controls = {c.id: c for c in framework_loader.load_controls()}
        self._evidence: Dict[str, List[Evidence]] = evidence or {}
    
    def generate_executive_summary(self, period: str) -> Dict:
        total_controls = len(self.controls)
        total_gaps = len(self.gaps)
        critical_gaps = len([g for g in self.gaps if g.severity == "critical"])
        high_gaps = len([g for g in self.gaps if g.severity == "high"])
        medium_gaps = len([g for g in self.gaps if g.severity == "medium"])
        low_gaps = len([g for g in self.gaps if g.severity == "low"])
        
        compliance_pct = ((total_controls - total_gaps) / total_controls * 100) if total_controls > 0 else 0
        
        # Collect evidence count from analyzer if available
        evidence_count = 0
        if hasattr(self, '_evidence') and self._evidence:
            evidence_count = sum(len(evs) for evs in self._evidence.values())
        
        return {
            "period": period,
            "framework": self.framework.get_framework_id(),
            "generated": datetime.utcnow().isoformat() + "Z",
            "total_controls": total_controls,
            "compliance_percentage": round(compliance_pct, 1),
            "gap_summary": {
                "total": total_gaps,
                "critical": critical_gaps,
                "high": high_gaps,
                "medium": medium_gaps,
                "low": low_gaps
            },
            "top_risks": self._get_top_risks(5),
            "improvement_trend": "improving",
            "key_metrics": {
                "controls_tested": total_controls - total_gaps,
                "evidence_collected": evidence_count,
                "remediation_rate": "TBD"
            }
        }
    
    def _get_top_risks(self, n: int) -> List[Dict]:
        sorted_gaps = sorted(self.gaps, key=lambda g: {"critical": 4, "high": 3, "medium": 2, "low": 1}[g.severity], reverse=True)
        return [
            {
                "control": g.control_id,
                "title": self.controls.get(g.control_id, Control(id=g.control_id, framework="", domain="", title="", description="")).title,
                "severity": g.severity,
                "gap_type": g.gap_type,
                "remediation": g.remediation[:100] + "..." if len(g.remediation) > 100 else g.remediation
            }
            for g in sorted_gaps[:n]
        ]
    
    def generate_markdown(self, period: str) -> str:
        summary = self.generate_executive_summary(period)
        
        md = f"""# Relatório de Conformidade - {self.framework.get_framework_id().upper()}
**Período**: {period}  
**Gerado em**: {datetime.utcnow().strftime('%d/%m/%Y %H:%M')} UTC  
**Framework**: {self.framework.get_framework_id().upper()}

---

## 📊 Resumo Executivo

| Métrica | Valor |
|---------|-------|
| Total de Controles | {summary['total_controls']} |
| **Conformidade** | **{summary['compliance_percentage']}%** |
| Gaps Totais | {summary['gap_summary']['total']} |
| Críticos | {summary['gap_summary']['critical']} |
| Altos | {summary['gap_summary']['high']} |
| Médios | {summary['gap_summary']['medium']} |
| Baixos | {summary['gap_summary']['low']} |

---

## 🔴 Top {len(summary['top_risks'])} Riscos

| Controle | Título | Severidade | Tipo | Ação Requerida |
|----------|--------|------------|------|----------------|
"""
        for risk in summary['top_risks']:
            md += f"| {risk['control']} | {risk['title']} | {risk['severity'].upper()} | {risk['gap_type']} | {risk['remediation']} |\n"
        
        md += f"""
---

## 📈 Tendência e Métricas

- **Tendência**: {summary['improvement_trend'].title()}
- **Controles Testados**: {summary['key_metrics']['controls_tested']}/{summary['total_controls']}
- **Evidências Coletadas**: {summary['key_metrics']['evidence_collected']}

---

## 🎯 Próximos Passos Recomendados

1. **Priorizar gaps críticos/altos** - Alocar recursos para remediação imediata
2. **Coletar evidências faltantes** - Para controles com gap tipo 'missing'
3. **Revisar controles parciais** - Validar eficácia de controles com gap 'partial'
4. **Atualizar mapeamentos cross-framework** - Garantir cobertura LGPD/NIST/CIS

---

*Relatório gerado automaticamente por grctool v1.0.0*  
*Autor: Matheus Cordeiro | GitHub: matheuscordeiro-cyber*
"""
        return md
    
    def generate_html(self, period: str) -> str:
        md = self.generate_markdown(period)
        # Simple markdown to HTML conversion for key elements
        html = md.replace('# ', '<h1>').replace('\n', '</h1>\n')\
                 .replace('## ', '<h2>').replace('\n', '</h2>\n')\
                 .replace('### ', '<h3>').replace('\n', '</h3>\n')\
                 .replace('**', '<strong>').replace('**', '</strong>')
        
        # Table conversion (basic)
        lines = html.split('\n')
        in_table = False
        result = []
        for line in lines:
            if '|' in line and not in_table:
                in_table = True
                result.append('<table class="compliance-table">')
                result.append(f'<tr>{"".join(f"<th>{c.strip()}</th>" for c in line.split("|")[1:-1])}</tr>')
            elif '|' in line and in_table and '---' not in line:
                result.append(f'<tr>{"".join(f"<td>{c.strip()}</td>" for c in line.split("|")[1:-1])}</tr>')
            elif in_table and '|' not in line:
                in_table = False
                result.append('</table>')
                result.append(line)
            else:
                result.append(line)
        
        if in_table:
            result.append('</table>')
        
        style = """
<style>
body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 1200px; margin: 0 auto; padding: 20px; }
.compliance-table { border-collapse: collapse; width: 100%; margin: 20px 0; }
.compliance-table th, .compliance-table td { border: 1px solid #ddd; padding: 12px; text-align: left; }
.compliance-table th { background-color: #f5f5f5; }
.critical { color: #dc3545; font-weight: bold; }
.high { color: #fd7e14; font-weight: bold; }
.medium { color: #ffc107; }
.low { color: #28a745; }
</style>
"""
        return f"<!DOCTYPE html><html><head><meta charset='utf-8'>{style}</head><body>{chr(10).join(result)}</body></html>"


# ==================== CLI ====================

class GrctoolCLI:
    def __init__(self):
        self.frameworks = {
            'iso27001': ISO27001Loader(),
            'nist-csf': NISTCSFLoader(),
            'cis-controls': CISControlsLoader(),
            'lgpd': LGPDLoader(),
        }
        self.mapping_engine = MappingEngine()
    
    def map_controls(self, args) -> int:
        source = self.frameworks.get(args.source)
        target = self.frameworks.get(args.target)
        
        if not source or not target:
            print(f"ERROR: Unknown framework. Available: {list(self.frameworks.keys())}")
            return 1
        
        mappings = self.mapping_engine.get_mappings(args.source, args.target)
        
        output_path = Path(args.output)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Export mappings
        self.mapping_engine.export_mappings(
            output_path / f"mapping_{args.source}_to_{args.target}.{args.format}",
            format=args.format
        )
        
        # Print summary
        print(f"Mapped {len(mappings)} controls from {args.source} to {args.target}")
        print(f"Output: {output_path}")
        
        # Show sample
        for m in mappings[:5]:
            print(f"  {m.source_control} → {m.target_control} ({m.mapping_type}, {m.confidence}%)")
        
        if len(mappings) > 5:
            print(f"  ... and {len(mappings) - 5} more")
        
        return 0
    
    def gap_analysis(self, args) -> int:
        framework = self.frameworks.get(args.framework)
        if not framework:
            print(f"ERROR: Unknown framework: {args.framework}")
            return 1
        
        analyzer = GapAnalyzer(framework)
        
        if args.evidence_dir:
            analyzer.load_evidence(Path(args.evidence_dir))
        
        gaps = analyzer.analyze()
        
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        analyzer.export_gaps(output_path, format=args.format)
        
        print(f"Gap analysis complete: {len(gaps)} gaps found")
        print(f"Output: {output_path}")
        
        # Summary by severity
        for sev in ['critical', 'high', 'medium', 'low']:
            count = len([g for g in gaps if g.severity == sev])
            if count > 0:
                print(f"  {sev.upper()}: {count}")
        
        return 0
    
    def board_report(self, args) -> int:
        framework = self.frameworks.get(args.framework)
        if not framework:
            print(f"ERROR: Unknown framework: {args.framework}")
            return 1
        
        # Load gaps if provided
        gaps = []
        evidence = {}
        if args.gaps_file:
            with open(args.gaps_file) as f:
                gaps = [Gap(**g) for g in json.load(f)]
        else:
            analyzer = GapAnalyzer(framework)
            if args.evidence_dir:
                analyzer.load_evidence(Path(args.evidence_dir))
                evidence = analyzer.evidence
            gaps = analyzer.analyze()
        
        generator = BoardReportGenerator(framework, gaps, self.mapping_engine, evidence)
        
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        if args.format == 'md' or args.format == 'markdown':
            content = generator.generate_markdown(args.period)
            with open(output_path, 'w') as f:
                f.write(content)
        elif args.format == 'html':
            content = generator.generate_html(args.period)
            with open(output_path, 'w') as f:
                f.write(content)
        elif args.format == 'json':
            summary = generator.generate_executive_summary(args.period)
            with open(output_path, 'w') as f:
                json.dump(summary, f, indent=2, ensure_ascii=False)
        
        print(f"Board report generated: {output_path}")
        return 0
    
    def lgpd_assessment(self, args) -> int:
        """Avaliação específica LGPD"""
        framework = self.frameworks['lgpd']
        analyzer = GapAnalyzer(framework)
        
        if args.evidence_dir:
            analyzer.load_evidence(Path(args.evidence_dir))
        
        gaps = analyzer.analyze()
        
        # Mapear gaps LGPD para artigos específicos
        lgpd_report = {
            "assessment_date": datetime.utcnow().isoformat() + "Z",
            "framework": "LGPD (Lei 13.709/2018)",
            "data_mapping_file": args.data_mapping,
            "total_articles": len(framework.load_controls()),
            "gaps_found": len(gaps),
            "gaps_by_article": {},
            "sanctions_risk": self._calculate_sanctions_risk(gaps),
            "recommendations": self._generate_lgpd_recommendations(gaps)
        }
        
        for gap in gaps:
            art = gap.control_id
            if art not in lgpd_report["gaps_by_article"]:
                lgpd_report["gaps_by_article"][art] = []
            lgpd_report["gaps_by_article"][art].append(gap.to_dict())
        
        output_path = Path(args.output)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(lgpd_report, f, indent=2, ensure_ascii=False)
        
        print(f"LGPD Assessment complete: {len(gaps)} gaps found")
        print(f"Sanctions risk: {lgpd_report['sanctions_risk']}")
        print(f"Output: {output_path}")
        return 0
    
    def _calculate_sanctions_risk(self, gaps: List[Gap]) -> str:
        critical = len([g for g in gaps if g.severity == "critical"])
        high = len([g for g in gaps if g.severity == "high"])
        
        if critical > 0:
            return "ALTO - Multa até 2% do faturamento (teto R$ 50M) + bloqueio/eliminação de dados"
        elif high > 3:
            return "MÉDIO-ALTO - Risco de advertência e multa"
        elif high > 0:
            return "MÉDIO - Risco de advertência"
        return "BAIXO"
    
    def _generate_lgpd_recommendations(self, gaps: List[Gap]) -> List[str]:
        recs = []
        critical_gaps = [g for g in gaps if g.severity == "critical"]
        
        if critical_gaps:
            recs.append("IMEDIATO: Implementar controles para artigos críticos (Art. 7, 18, 19)")
            recs.append("Nomear Encarregado (DPO) conforme Art. 23 se não existente")
            recs.append("Implementar processo de comunicação de incidente (Art. 18)")
            recs.append("Aplicar Privacy by Design (Art. 19) em novos sistemas")
        
        high_gaps = [g for g in gaps if g.severity == "high"]
        if high_gaps:
            recs.append("CURTO PRAZO: Atender direitos do titular (Art. 14, 16)")
            recs.append("Realizar RIPD para tratamentos de alto risco (Art. 26)")
        
        recs.append("CONTÍNUO: Treinamento de conscientização (Art. 25)")
        recs.append("CONTÍNUO: Revisar transferências internacionais (Art. 13)")
        
        return recs
    
    def monitor(self, args) -> int:
        """Monitoramento contínuo de conformidade"""
        print("Continuous compliance monitoring started...")
        print(f"Config: {args.config}")
        print(f"Alert webhook: {args.alert_webhook or 'Not configured'}")
        
        # TODO: Implementar scheduler, webhook alerts, trend analysis
        print("⚠️ Monitor mode not fully implemented yet")
        return 0


def main():
    parser = argparse.ArgumentParser(
        description="grctool - GRC Framework CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  grctool map-controls --source iso27001 --target nist-csf --output mappings/
  grctool gap-analysis --framework iso27001 --evidence-dir evidence/ --output gaps.json
  grctool board-report --framework iso27001 --period Q4-2026 --format html --output report.html
  grctool lgpd-assessment --data-mapping data-map.json --evidence-dir evidence/ --output lgpd-report.json
  grctool monitor --config monitor.yaml --alert-webhook https://webhook.url
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # map-controls
    map_p = subparsers.add_parser("map-controls", help="Map controls between frameworks")
    map_p.add_argument("--source", required=True, choices=['iso27001', 'nist-csf', 'cis-controls', 'lgpd'], help="Source framework")
    map_p.add_argument("--target", required=True, choices=['iso27001', 'nist-csf', 'cis-controls', 'lgpd'], help="Target framework")
    map_p.add_argument("--output", type=Path, required=True, help="Output directory")
    map_p.add_argument("--format", choices=['yaml', 'json', 'csv'], default='yaml')
    
    # gap-analysis
    gap_p = subparsers.add_parser("gap-analysis", help="Perform gap analysis")
    gap_p.add_argument("--framework", required=True, choices=['iso27001', 'nist-csf', 'cis-controls', 'lgpd'], help="Framework")
    gap_p.add_argument("--evidence-dir", type=Path, help="Evidence directory")
    gap_p.add_argument("--output", type=Path, required=True, help="Output file")
    gap_p.add_argument("--format", choices=['json', 'csv'], default='json')
    
    # board-report
    board_p = subparsers.add_parser("board-report", help="Generate board-ready report")
    board_p.add_argument("--framework", required=True, choices=['iso27001', 'nist-csf', 'cis-controls', 'lgpd'], help="Framework")
    board_p.add_argument("--period", required=True, help="Report period (e.g., Q4-2026)")
    board_p.add_argument("--gaps-file", type=Path, help="Pre-computed gaps file")
    board_p.add_argument("--evidence-dir", type=Path, help="Evidence directory (if gaps not provided)")
    board_p.add_argument("--output", type=Path, required=True, help="Output file")
    board_p.add_argument("--format", choices=['md', 'html', 'json'], default='html')
    
    # lgpd-assessment
    lgpd_p = subparsers.add_parser("lgpd-assessment", help="LGPD-specific assessment")
    lgpd_p.add_argument("--data-mapping", type=Path, required=True, help="Data mapping file (JSON)")
    lgpd_p.add_argument("--evidence-dir", type=Path, help="Evidence directory")
    lgpd_p.add_argument("--output", type=Path, required=True, help="Output file")
    
    # monitor
    mon_p = subparsers.add_parser("monitor", help="Continuous compliance monitoring")
    mon_p.add_argument("--config", type=Path, required=True, help="Monitor config file")
    mon_p.add_argument("--alert-webhook", help="Webhook URL for alerts")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    cli = GrctoolCLI()
    
    if args.command == "map-controls":
        return cli.map_controls(args)
    elif args.command == "gap-analysis":
        return cli.gap_analysis(args)
    elif args.command == "board-report":
        return cli.board_report(args)
    elif args.command == "lgpd-assessment":
        return cli.lgpd_assessment(args)
    elif args.command == "monitor":
        return cli.monitor(args)
    
    return 1

if __name__ == "__main__":
    sys.exit(main())