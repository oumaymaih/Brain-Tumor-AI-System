

from services.rag.get_llm import get_llm
from services.classification.inference import predict_classification
from services.segmentation.inference import predict_segmentation

from core.aggregator import aggregate_results

from services.rag.report_generator import generate_report

from services.reporting.json_exporter import export_json_report
from services.reporting.txt_exporter import export_txt_report


def run_pipeline(image_path):

    # =========================
    # 1. Classification
    # =========================
    print("\n[1] Classification...")

    classification_result = predict_classification(
        image_path
    )

    print("✅ Classification terminée")

    # =========================
    # 2. Segmentation
    # =========================
    print("\n[2] Segmentation...")

    segmentation_result = predict_segmentation(
        image_path
    )

    print("✅ Segmentation terminée")

    # =========================
    # 3. Aggregation / Measurements
    # =========================
    print("\n[3] Aggregation...")

    aggregated_result = aggregate_results(
        classification_result,
        segmentation_result
    )

    print("✅ Aggregation terminée")

    # =========================
    # 4. RAG Report Generation
    # =========================
    print("\n[4] Génération rapport médical...")
 
    llm = get_llm()

    report = generate_report(
        aggregated_result,
        llm
    )

    print("✅ Rapport généré")

    # =========================
    # 5. Résultat final
    # =========================
    result = {
    "classification": classification_result,
    "segmentation": segmentation_result,
    "aggregated_result": aggregated_result,
    "medical_report": report
    }

    json_report_path = export_json_report(
        result
    )

    txt_report_path = export_txt_report(
        result
    )

    final_result = {
    "classification": classification_result,
    "segmentation": segmentation_result,
    "aggregated_result": aggregated_result,
    "medical_report": report,
    "json_report_path": json_report_path,
    "txt_report_path": txt_report_path
    }


    return final_result
