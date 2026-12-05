"""مولّد تلقائياً — مكتبة toolbox_core لـ APL.

مكتبة toolbox_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toolbox_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOOLBOX_CORE_FUNCS = {
    "تولبوكس_كور_اوث_ميثودس_اجيت_جوجل_يد_توكين": "toolbox_core.auth_methods.aget_google_id_token",
    "تولبوكس_كور_اوث_ميثودس_جلب_جوجل_توكين_فروم_اود": "toolbox_core.auth_methods.get_google_token_from_aud",
    "تولبوكس_كور_اوث_ميثودس_جلب_جوجل_يد_توكين": "toolbox_core.auth_methods.get_google_id_token",
    "تولبوكس_كور_بروتوكول_اديتيونال_بروبيرتيس_ستشيما": "toolbox_core.protocol.AdditionalPropertiesSchema",
    "تولبوكس_كور_بروتوكول_اديتيونال_بروبيرتيس_ستشيما_جلب_قيمة_نوع": "toolbox_core.protocol.AdditionalPropertiesSchema.get_value_type",
    "تولبوكس_كور_بروتوكول_باراميتير_ستشيما": "toolbox_core.protocol.ParameterSchema",
    "تولبوكس_كور_بروتوكول_باراميتير_ستشيما_إلى_بارام": "toolbox_core.protocol.ParameterSchema.to_param",
    "تولبوكس_كور_بروتوكول_بروتوكول": "toolbox_core.protocol.Protocol",
    "تولبوكس_كور_بروتوكول_بروتوكول_جلب_سوبورتيد_مكب_فيرسيونس": "toolbox_core.protocol.Protocol.get_supported_mcp_versions",
    "تولبوكس_كور_بروتوكول_تول_ستشيما": "toolbox_core.protocol.ToolSchema",
    "تولبوكس_كور_بروتوكول_تيليميتري_اتريبوتيس": "toolbox_core.protocol.TelemetryAttributes",
    "تولبوكس_كور_بروتوكول_مانيفيست_ستشيما": "toolbox_core.protocol.ManifestSchema",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول": "toolbox_core.sync_tool.ToolboxSyncTool",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول_أضف_اوث_توكين_جيتير": "toolbox_core.sync_tool.ToolboxSyncTool.add_auth_token_getter",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول_أضف_اوث_توكين_جيتيرس": "toolbox_core.sync_tool.ToolboxSyncTool.add_auth_token_getters",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول_أضف_تيليميتري_اتريبوتيس": "toolbox_core.sync_tool.ToolboxSyncTool.add_telemetry_attributes",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول_بيند_بارام": "toolbox_core.sync_tool.ToolboxSyncTool.bind_param",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول_بيند_بارامس": "toolbox_core.sync_tool.ToolboxSyncTool.bind_params",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول_بيند_سيكور_بارام": "toolbox_core.sync_tool.ToolboxSyncTool.bind_secure_param",
    "تولبوكس_كور_تزامن_تول_تولبوكس_تزامن_تول_بيند_سيكور_بارامس": "toolbox_core.sync_tool.ToolboxSyncTool.bind_secure_params",
    "تولبوكس_كور_تزامن_كلينت_تولبوكس_تزامن_كلينت": "toolbox_core.sync_client.ToolboxSyncClient",
    "تولبوكس_كور_تزامن_كلينت_تولبوكس_تزامن_كلينت_أضف_هيديرس": "toolbox_core.sync_client.ToolboxSyncClient.add_headers",
    "تولبوكس_كور_تزامن_كلينت_تولبوكس_تزامن_كلينت_أغلق": "toolbox_core.sync_client.ToolboxSyncClient.close",
    "تولبوكس_كور_تزامن_كلينت_تولبوكس_تزامن_كلينت_حمّل_تول": "toolbox_core.sync_client.ToolboxSyncClient.load_tool",
    "تولبوكس_كور_تزامن_كلينت_تولبوكس_تزامن_كلينت_حمّل_تولسيت": "toolbox_core.sync_client.ToolboxSyncClient.load_toolset",
    "تولبوكس_كور_تول_تولبوكس_تول": "toolbox_core.tool.ToolboxTool",
    "تولبوكس_كور_تول_تولبوكس_تول_أضف_اوث_توكين_جيتير": "toolbox_core.tool.ToolboxTool.add_auth_token_getter",
    "تولبوكس_كور_تول_تولبوكس_تول_أضف_اوث_توكين_جيتيرس": "toolbox_core.tool.ToolboxTool.add_auth_token_getters",
    "تولبوكس_كور_تول_تولبوكس_تول_أضف_تيليميتري_اتريبوتيس": "toolbox_core.tool.ToolboxTool.add_telemetry_attributes",
    "تولبوكس_كور_تول_تولبوكس_تول_بيند_بارام": "toolbox_core.tool.ToolboxTool.bind_param",
    "تولبوكس_كور_تول_تولبوكس_تول_بيند_بارامس": "toolbox_core.tool.ToolboxTool.bind_params",
    "تولبوكس_كور_تول_تولبوكس_تول_بيند_سيكور_بارام": "toolbox_core.tool.ToolboxTool.bind_secure_param",
    "تولبوكس_كور_تول_تولبوكس_تول_بيند_سيكور_بارامس": "toolbox_core.tool.ToolboxTool.bind_secure_params",
    "تولبوكس_كور_كلينت_تولبوكس_كلينت": "toolbox_core.client.ToolboxClient",
    "تولبوكس_كور_كلينت_تولبوكس_كلينت_أضف_هيديرس": "toolbox_core.client.ToolboxClient.add_headers",
    "تولبوكس_كور_كلينت_تولبوكس_كلينت_أغلق": "toolbox_core.client.ToolboxClient.close",
    "تولبوكس_كور_كلينت_تولبوكس_كلينت_حمّل_تول": "toolbox_core.client.ToolboxClient.load_tool",
    "تولبوكس_كور_كلينت_تولبوكس_كلينت_حمّل_تولسيت": "toolbox_core.client.ToolboxClient.load_toolset",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_إنشاء_تراسيبارينت_فروم_كونتيكست": "toolbox_core.mcp_transport.telemetry.create_traceparent_from_context",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_إنشاء_تراسيستات_فروم_كونتيكست": "toolbox_core.mcp_transport.telemetry.create_tracestate_from_context",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_إنشاء_سيسيون_دوراتيون_هيستوجرام": "toolbox_core.mcp_transport.telemetry.create_session_duration_histogram",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_إنشاء_وبيراتيون_دوراتيون_هيستوجرام": "toolbox_core.mcp_transport.telemetry.create_operation_duration_histogram",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_بدء_سبان": "toolbox_core.mcp_transport.telemetry.start_span",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_جلب_تراسير": "toolbox_core.mcp_transport.telemetry.get_tracer",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_جلب_ميتير": "toolbox_core.mcp_transport.telemetry.get_meter",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ريسولف_تيليميتري_ينابليد": "toolbox_core.mcp_transport.telemetry.resolve_telemetry_enabled",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ريكورد_خطأ_فروم_جسونربك": "toolbox_core.mcp_transport.telemetry.record_error_from_jsonrpc",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ريكورد_سيسيون_دوراتيون": "toolbox_core.mcp_transport.telemetry.record_session_duration",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ريكورد_وبيراتيون_دوراتيون": "toolbox_core.mcp_transport.telemetry.record_operation_duration",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_نهاية_سبان": "toolbox_core.mcp_transport.telemetry.end_span",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_يكستراكت_سيرفير_معلومات": "toolbox_core.mcp_transport.telemetry.extract_server_info",
    "تولبوكس_كور_وتيلس_إنشاء_فونك_دوكسترينج": "toolbox_core.utils.create_func_docstring",
    "تولبوكس_كور_وتيلس_بارامس_إلى_بيدانتيك_موديل": "toolbox_core.utils.params_to_pydantic_model",
    "تولبوكس_كور_وتيلس_ريسولف_قيمة": "toolbox_core.utils.resolve_value",
    "تولبوكس_كور_وتيلس_فاليدات_ونوسيد_ريكويريمينتس": "toolbox_core.utils.validate_unused_requirements",
    "تولبوكس_كور_وتيلس_وارن_يف_هتب_اند_هيديرس": "toolbox_core.utils.warn_if_http_and_headers",
    "تولبوكس_كور_وتيلس_يدينتيفي_اوث_ريكويريمينتس": "toolbox_core.utils.identify_auth_requirements",
    "تولبوكس_كور_يترانسبورت_I_ترانسبورت": "toolbox_core.itransport.ITransport",
    "تولبوكس_كور_يترانسبورت_I_ترانسبورت_أغلق": "toolbox_core.itransport.ITransport.close",
    "تولبوكس_كور_يترانسبورت_I_ترانسبورت_تول_جلب": "toolbox_core.itransport.ITransport.tool_get",
    "تولبوكس_كور_يترانسبورت_I_ترانسبورت_تول_ينفوك": "toolbox_core.itransport.ITransport.tool_invoke",
    "تولبوكس_كور_يترانسبورت_I_ترانسبورت_تولس_قائمة": "toolbox_core.itransport.ITransport.tools_list",
    "تولبوكس_كور_يكسيبتيونس_بروتوكول_نيجوتياتيون_خطأ": "toolbox_core.exceptions.ProtocolNegotiationError",
    "تولبوكس_كور_يكسيبتيونس_تولبوكس_خطأ": "toolbox_core.exceptions.ToolboxError",
}

TOOLBOX_CORE_CONSTS = {
    "تولبوكس_كور_اوث_ميثودس_افتراضي_CLOCK_SKEW": "toolbox_core.auth_methods.DEFAULT_CLOCK_SKEW",
    "تولبوكس_كور_اوث_ميثودس_بيرير_TOKEN_بريفيكس": "toolbox_core.auth_methods.BEARER_TOKEN_PREFIX",
    "تولبوكس_كور_بروتوكول_بروتوكول_MCP": "toolbox_core.protocol.Protocol.MCP",
    "تولبوكس_كور_بروتوكول_بروتوكول_MCP_DRAFT": "toolbox_core.protocol.Protocol.MCP_DRAFT",
    "تولبوكس_كور_بروتوكول_بروتوكول_MCP_لاتيست": "toolbox_core.protocol.Protocol.MCP_LATEST",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_ERROR_TYPE": "toolbox_core.mcp_transport.telemetry.ATTR_ERROR_TYPE",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_GEN_AI_TOOL_NAME": "toolbox_core.mcp_transport.telemetry.ATTR_GEN_AI_TOOL_NAME",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_GEN_AI_برومبت_NAME": "toolbox_core.mcp_transport.telemetry.ATTR_GEN_AI_PROMPT_NAME",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_GEN_AI_وبيراتيون_NAME": "toolbox_core.mcp_transport.telemetry.ATTR_GEN_AI_OPERATION_NAME",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_MCP_بروتوكول_فيرسيون": "toolbox_core.mcp_transport.telemetry.ATTR_MCP_PROTOCOL_VERSION",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_MCP_سيسيون_ID": "toolbox_core.mcp_transport.telemetry.ATTR_MCP_SESSION_ID",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_MCP_ميثود_NAME": "toolbox_core.mcp_transport.telemetry.ATTR_MCP_METHOD_NAME",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_سيرفير_PORT": "toolbox_core.mcp_transport.telemetry.ATTR_SERVER_PORT",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_سيرفير_ادريس": "toolbox_core.mcp_transport.telemetry.ATTR_SERVER_ADDRESS",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_نيتورك_بروتوكول_NAME": "toolbox_core.mcp_transport.telemetry.ATTR_NETWORK_PROTOCOL_NAME",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_ATTR_نيتورك_ترانسبورت": "toolbox_core.mcp_transport.telemetry.ATTR_NETWORK_TRANSPORT",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_تيليميتري_افيلابل": "toolbox_core.mcp_transport.telemetry.TELEMETRY_AVAILABLE",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_متري_كلينت_سيسيون_دوراتيون": "toolbox_core.mcp_transport.telemetry.METRIC_CLIENT_SESSION_DURATION",
    "تولبوكس_كور_مكب_ترانسبورت_تيليميتري_متري_كلينت_وبيراتيون_دوراتيون": "toolbox_core.mcp_transport.telemetry.METRIC_CLIENT_OPERATION_DURATION",
}

IMPORT_MODULES = ['toolbox_core', 'toolbox_core.auth_methods', 'toolbox_core.client', 'toolbox_core.exceptions', 'toolbox_core.itransport', 'toolbox_core.mcp_transport.telemetry', 'toolbox_core.protocol', 'toolbox_core.sync_client', 'toolbox_core.sync_tool', 'toolbox_core.tool', 'toolbox_core.utils']
IMPORT_CHECK = r"(?<![\w.])(?:toolbox_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOOLBOX_CORE_HELP = [
    "# toolbox_core - مكتبة toolbox_core للغة APL",
]

_TOOLBOX_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toolbox_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOOLBOX_CORE_CONSTS:
        return TOOLBOX_CORE_CONSTS[word]
    if word in TOOLBOX_CORE_FUNCS:
        return TOOLBOX_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOOLBOX_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOOLBOX_CORE_TOKEN.sub(_toolbox_core_replace, text)
