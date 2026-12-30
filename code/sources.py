"""One list of every source document: file name, address, and full reference.

Plain-language note: this is the bibliography in computer-readable form.
You only need to open it if a link changes.
"""
ERCOT = "https://www.ercot.com/files/docs/2026/"
PJM = "https://www.pjm.com/-/media/DotCom/"
LAS = PJM + "committees-groups/subcommittees/las/2026/20260929/20260929-item-"
SOURCES = {
 # key: (file, url, reference)
 "FR": ("fr_public_inspection.pdf", "https://public-inspection.federalregister.gov/2026-24077.pdf",
   "U.S. Energy Information Administration. Agency Information Collection Proposed New Survey (Form EIA-872, Data Center Energy Consumption Survey). 91 FR 76760, FR Doc. 2026-24077, November 27, 2026."),
 "FRAPI": ("fr_api.json", "https://www.federalregister.gov/api/v1/documents/2026-24077.json", None),
 "TXRULE": ("puct_25.194_final.pdf", "https://ftp.puc.texas.gov/public/puct-info/agency/rulesnlaws/subrules/electric/25.194/25.194.pdf",
   "Public Utility Commission of Texas. 16 TAC §25.194, Large Load Interconnection Standards. Project No. 58481, effective October 8, 2026."),
 "LLWG": ("ercot_llwg_june.pptx", ERCOT + "06/18/June-19-LLWG-Report.pptx",
   "ERCOT. Large Load Interconnection Status Update. Large Load Working Group, June 19, 2026 (data as of June 18, 2026)."),
 "TACMAR": ("ercot_tac_mar.pptx", ERCOT + "03/27/March-TAC-Report-Updated_03262026.pptx", "ERCOT. Large Load Interconnection Status Update. Technical Advisory Committee, March 26, 2026."),
 "LLWGAPR": ("ercot_llwg_apr.pptx", ERCOT + "04/24/April-24-LLWG-Report_042426.pptx", "ERCOT. Large Load Interconnection Status Update. Large Load Working Group, April 24, 2026."),
 "LLWGMAY": ("ercot_llwg_may.pptx", ERCOT + "05/21/May-21-LLWG-Report.pptx", "ERCOT. Large Load Interconnection Status Update. Large Load Working Group, May 21, 2026."),
 "MOO11": ("ercot_moo_2026-11.pdf", ERCOT + "12/17/ERCOT-Monthly-Operational-Overview-November-2026.pdf", "ERCOT. Monthly Operational Overview, November 2026 (posted December 17, 2026)."),
 "NERC": ("nerc_wp.pdf", "https://www.nerc.com/globalassets/who-we-are/standing-committees/rstc/whitepaper-characteristics-and-risks-of-emerging-large-loads.pdf", "NERC Large Loads Task Force. Characteristics and Risks of Emerging Large Loads. White paper, July 2025."),
 "MOO7": ("ercot_moo_2026-07.pdf", ERCOT + "08/17/ERCOT-Monthly-Operational-Overview-July-2026.pdf", None),
 "MOO8": ("ercot_moo_2026-08.pdf", ERCOT + "09/16/ERCOT-Monthly-Operational-Overview-August-2026.pdf", None),
 "MOO9": ("ercot_moo_2026-09.pdf", ERCOT + "10/16/ERCOT-Monthly-Operational-Overview-September.pdf", None),
 "MOO": ("ercot_moo_2026-10.pdf", ERCOT + "11/17/ERCOT-Monthly-Operational-Overview-October-2026.pdf",
   "ERCOT. Monthly Operational Overview, October 2026 (posted November 17, 2026), and the July, August and September 2026 editions."),
 "IMPACT": ("ercot_impact_dec2026.pdf", ERCOT + "12/10/ERCOT-Data-Center-State-and-Community-Impact-Report-2026-.pdf",
   "ERCOT. Data Center State and Community Impact Report 2026. December 10, 2026."),
 "M19": ("pjm_m19.pdf", PJM + "documents/manuals/m19.pdf",
   "PJM Interconnection. Manual 19: Load Forecasting and Analysis, Revision 39, Attachment B. Effective June 30, 2026."),
 "FERC": ("ferc_er26-3515.pdf", "https://www.pjm.com/pjmfiles/directory/etariff/FercOrders/9207/20261009-er26-3515-000.pdf",
   "Federal Energy Regulatory Commission. PJM Interconnection, L.L.C., 197 FERC ¶ 61,019, Docket No. ER26-3515-000, October 9, 2026."),
 "AES26": ("pjm_aes2026.pdf", PJM + "planning/res-adeq/load-forecast/dayton-documentation.pdf",
   "AES Ohio. 2026 Large Load Forecast Adjustment Methodology Document. January 6, 2026."),
 "AES27": ("pjm_aes2027.pdf", LAS + "5j---dayton_aes.pdf",
   "AES Ohio. 2027 PJM Large Load Adjustment Request. PJM Load Analysis Subcommittee, September 2026."),
 "DLC": ("pjm_duq.pdf", LAS + "5g---duquesne.pdf",
   "Duquesne Light Company. Large Load Adjustment. PJM Load Analysis Subcommittee, September 2026."),
 "EXC": ("pjm_exelon.pdf", LAS + "5i---exelon.pdf",
   "Exelon. 2027 PJM Large Load Submission. PJM Load Analysis Subcommittee, September 29, 2026."),
 "NOVEC": ("pjm_novec.pdf", LAS + "5b---novec.pdf",
   "Northern Virginia Electric Cooperative. Large Load Adjustment Request. PJM Load Analysis Subcommittee, September 29, 2026."),
 "DOM": ("pjm_dominion_doc.pdf", PJM + "planning/res-adeq/load-forecast/dominion-documentation.pdf",
   "Dominion Energy. Data Center Large Load Adjustment, letter to the PJM Load Analysis Team. January 6, 2026."),
 "AEP": ("aep_tariff_dec2026.pdf", "https://www.aepohio.com/lib/docs/ratesandtariffs/Ohio/December_2026_Ohio_Power_Tariff_Book.pdf",
   "Ohio Power Company (AEP Ohio). Schedule DCT (Data Center Tariff), P.U.C.O. No. 22, Sheets 223-1 to 223-8. Effective August 28, 2026."),
 "GS5": ("dominion_gs5.pdf", "https://www.scc.virginia.gov/docketsearch/DOCS/8f5h01%21.PDF",
   "Virginia Electric and Power Company. Terms and Conditions Section XXVII and Rate Schedule GS-5. Virginia SCC Case No. PUR-2025-00058, accepted October 14, 2026, effective January 1, 2027."),
 "EPRI": ("epri_pi2026.pdf", "https://restservice.epri.com/publicdownload/000000003002034696/0/Product",
   "EPRI. Powering Intelligence 2026: Updated Scenarios of U.S. Data Center Electricity Use and Power Strategies. February 2026."),
 "ARX": ("arxiv_2611.14759.pdf", "https://arxiv.org/pdf/2611.14759",
   "Porkar, B., and Ghassemi, M. U.S. Data Center Growth Through 2030: A Critical Review of Grid Adequacy and Transmission Expansion Planning. arXiv:2611.14759, 2026."),
 # EIA's site does not allow automated download: save these two by hand into data/raw
 "EIAINS": ("eia872_instructions.pdf", "https://www.eia.gov/survey/form/eia_872/proposed/instructions.pdf",
   "U.S. Energy Information Administration. Form EIA-872, Data Center Energy Consumption Survey: Respondent Instructions (proposed). November 2026."),
 "EIAFORM": ("eia872_form.xlsx", "https://www.eia.gov/survey/form/eia_872/proposed/form.xlsx",
   "U.S. Energy Information Administration. Form EIA-872 (prototype workbook, reporting year 2026). November 2026."),
}
MANUAL = ("EIAINS", "EIAFORM")
