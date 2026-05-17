from presidio_analyzer import AnalyzerEngine
from presidio_analyzer import Pattern, PatternRecognizer
from presidio_analyzer.nlp_engine import NlpEngineProvider
from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import OperatorConfig

configuration = {
    "nlp_engine_name": "spacy",
    "models": [
        {
            "lang_code": "en",
            "model_name": "en_core_web_sm"
        }
    ]
}

provider = NlpEngineProvider(
    nlp_configuration=configuration
)

nlp_engine = provider.create_engine()

analyzer = AnalyzerEngine(
    nlp_engine=nlp_engine
)

anonymizer = AnonymizerEngine()

# API KEY

api_pattern = Pattern(
    name="api_pattern",
    regex=r'API-\d{4}',
    score=0.9
)

api_recognizer = PatternRecognizer(
    supported_entity="API_KEY",
    patterns=[api_pattern],
    context=["key", "api", "token", "secret", "password"] # Context words [cite: 91]
)

analyzer.registry.add_recognizer(api_recognizer)

# Pakistani Phone

phone_pattern = Pattern(
    name="pk_phone",
    regex=r'03\d{9}',
    score=0.85
)

phone_recognizer = PatternRecognizer(
    supported_entity="PK_PHONE",
    patterns=[phone_pattern],
    context=["phone", "mobile", "contact", "call", "number"] # Context words [cite: 91]
)

analyzer.registry.add_recognizer(phone_recognizer)

# Internal ID

id_pattern = Pattern(
    name="internal_id",
    regex=r'ID-\d{3}',
    score=0.8
)

id_recognizer = PatternRecognizer(
    supported_entity="INTERNAL_ID",
    patterns=[id_pattern],
    context=["id", "identification", "internal", "employee", "record"] # Context words [cite: 91]
)

analyzer.registry.add_recognizer(id_recognizer)

# CNIC

cnic_pattern = Pattern(
    name="cnic_pattern",
    regex=r'\d{5}-\d{7}-\d',
    score=0.95
)

cnic_recognizer = PatternRecognizer(
    supported_entity="CNIC",
    patterns=[cnic_pattern],
    context=["cnic", "identity", "card", "nic", "citizen"] # Context words [cite: 91]
)

analyzer.registry.add_recognizer(cnic_recognizer)

def detect_pii(text):
    allowed_entities = [

        "PHONE_NUMBER",
        "EMAIL_ADDRESS",
        "PK_PHONE",
        "API_KEY",
        "INTERNAL_ID",
        "CNIC"
    ]
    results = analyzer.analyze(
        text=text,
        language="en"
    )

    return results

def anonymize_text(text, results):

    operators = {
        "PHONE_NUMBER": OperatorConfig(
            "replace",
            {"new_value": "<PHONE>"}
        ),

        "PK_PHONE": OperatorConfig(
            "replace",
            {"new_value": "<PHONE>"}
        ),

        "EMAIL_ADDRESS": OperatorConfig(
            "replace",
            {"new_value": "<EMAIL>"}
        ),

        "API_KEY": OperatorConfig(
            "replace",
            {"new_value": "<API_KEY>"}
        ),

        "INTERNAL_ID": OperatorConfig(
            "replace",
            {"new_value": "<INTERNAL_ID>"}
        ),

        "CNIC": OperatorConfig(
            "replace",
            {"new_value": "<CNIC>"}
        )
    }

    result = anonymizer.anonymize(
        text=text,
        analyzer_results=results,
        operators=operators
    )

    return result.text