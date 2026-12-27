import operator
from typing import Annotated, List, Dict, Optional, Any, TypedDict

# define the schema for a single compliance result
# Error report  
class ComplianceIssue(TypedDict):
    category: str
    description: str    # Specific detail of voilation
    severity: str       # CRITICAL | WARNING
    timestamp: Optional[str]

# Define the global graph state
# This defines the state that gets passed around in the agentic workflow 
class VideoAuditState(TypedDict):
    '''
    Defines the data schema for laggraph execution content
    main container: holds all the information about the audit
    right from the inital URL to the final report
    '''
    # input parameters
    video_url : str
    video_id : str

    # ingestion and extraction data
    local_file_path : Optional[str]
    video_metadata : Dict[str, Any] #{'Duration': 15, 'Resolution': '1080p'}
    transcript : Optional[str]  # Fully extracted speech-to-text
    ocr_text : List[str]

    # Analysis output
    # Stores the list of all the voilations found by AI
    compliance_results : Annotated[List[ComplianceIssue], operator.add]

    # final deliverables
    final_status : str  # PASS | FAIL
    final_report : str  # markdown format

    # system observability
    # errors: API timeout, system level errors
    # stores the system level crashes 
    errors : Annotated[List[str], operator.add]