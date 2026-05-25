import json
import os
from datetime import datetime

def export_json_report(result):
    os.makedirs("C:\\Users\\info\\OneDrive\\Desktop\\TumorAI_System\\TumorAI_System\\data\\reports\\json", exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"medical_report_{timestamp}.json"
    
    output_path = os.path.join(
        "C:\\Users\\info\\OneDrive\\Desktop\\TumorAI_System\\TumorAI_System\\data\\reports\\json",
        filename
    )

    with open(output_path, "w", encoding="utf-8") as f:

        json.dump(
            result,
            f,
            indent=4
        )

    return output_path