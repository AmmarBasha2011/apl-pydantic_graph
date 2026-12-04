"""مولّد تلقائياً — مكتبة pydantic_graph لـ APL.

مكتبة pydantic_graph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_graph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_GRAPH_FUNCS = {
    "بيدانتيك_جراف_اربط_اربط": "pydantic_graph.join.Join",
    "بيدانتيك_جراف_اربط_اربط_اس_نود": "pydantic_graph.join.Join.as_node",
    "بيدانتيك_جراف_اربط_اربط_حالة": "pydantic_graph.join.JoinState",
    "بيدانتيك_جراف_اربط_اربط_ريدوك": "pydantic_graph.join.Join.reduce",
    "بيدانتيك_جراف_اربط_اربط_نود": "pydantic_graph.join.JoinNode",
    "بيدانتيك_جراف_اربط_اربط_نود_شغّل": "pydantic_graph.join.JoinNode.run",
    "بيدانتيك_جراف_اربط_ريدوسير_كونتيكست": "pydantic_graph.join.ReducerContext",
    "بيدانتيك_جراف_اربط_ريدوسير_كونتيكست_كانسيل_سيبلينج_تاسكس": "pydantic_graph.join.ReducerContext.cancel_sibling_tasks",
    "بيدانتيك_جراف_اربط_ريدوك_أول_قيمة": "pydantic_graph.join.ReduceFirstValue",
    "بيدانتيك_جراف_اربط_ريدوك_قائمة_ألحق": "pydantic_graph.join.reduce_list_append",
    "بيدانتيك_جراف_اربط_ريدوك_قائمة_مدّد": "pydantic_graph.join.reduce_list_extend",
    "بيدانتيك_جراف_اربط_ريدوك_قاموس_حدّث": "pydantic_graph.join.reduce_dict_update",
    "بيدانتيك_جراف_اربط_ريدوك_مجموع": "pydantic_graph.join.reduce_sum",
    "بيدانتيك_جراف_اربط_ريدوك_نول": "pydantic_graph.join.reduce_null",
    "بيدانتيك_جراف_اربط_سوبورتس_مجموع": "pydantic_graph.join.SupportsSum",
    "بيدانتيك_جراف_باثس_برودكاست_ماركير": "pydantic_graph.paths.BroadcastMarker",
    "بيدانتيك_جراف_باثس_ترانسفورم_فونكتيون": "pydantic_graph.paths.TransformFunction",
    "بيدانتيك_جراف_باثس_ترانسفورم_ماركير": "pydantic_graph.paths.TransformMarker",
    "بيدانتيك_جراف_باثس_ديستيناتيون_ماركير": "pydantic_graph.paths.DestinationMarker",
    "بيدانتيك_جراف_باثس_طبّق_ماركير": "pydantic_graph.paths.MapMarker",
    "بيدانتيك_جراف_باثس_لابيل_ماركير": "pydantic_graph.paths.LabelMarker",
    "بيدانتيك_جراف_باثس_مسار": "pydantic_graph.paths.Path",
    "بيدانتيك_جراف_باثس_مسار_بويلدير": "pydantic_graph.paths.PathBuilder",
    "بيدانتيك_جراف_باثس_مسار_بويلدير_إلى": "pydantic_graph.paths.PathBuilder.to",
    "بيدانتيك_جراف_باثس_مسار_بويلدير_برودكاست": "pydantic_graph.paths.PathBuilder.broadcast",
    "بيدانتيك_جراف_باثس_مسار_بويلدير_ترانسفورم": "pydantic_graph.paths.PathBuilder.transform",
    "بيدانتيك_جراف_باثس_مسار_بويلدير_طبّق": "pydantic_graph.paths.PathBuilder.map",
    "بيدانتيك_جراف_باثس_مسار_بويلدير_لابيل": "pydantic_graph.paths.PathBuilder.label",
    "بيدانتيك_جراف_باثس_يدج_مسار": "pydantic_graph.paths.EdgePath",
    "بيدانتيك_جراف_باثس_يدج_مسار_بويلدير": "pydantic_graph.paths.EdgePathBuilder",
    "بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_إلى": "pydantic_graph.paths.EdgePathBuilder.to",
    "بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_برودكاست": "pydantic_graph.paths.EdgePathBuilder.broadcast",
    "بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_ترانسفورم": "pydantic_graph.paths.EdgePathBuilder.transform",
    "بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_طبّق": "pydantic_graph.paths.EdgePathBuilder.map",
    "بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_لابيل": "pydantic_graph.paths.EdgePathBuilder.label",
    "بيدانتيك_جراف_بارينت_فوركس_بارينت_فورك": "pydantic_graph.parent_forks.ParentFork",
    "بيدانتيك_جراف_بارينت_فوركس_بارينت_فورك_فيندير": "pydantic_graph.parent_forks.ParentForkFinder",
    "بيدانتيك_جراف_بارينت_فوركس_بارينت_فورك_فيندير_جد_بارينت_فورك": "pydantic_graph.parent_forks.ParentForkFinder.find_parent_fork",
    "بيدانتيك_جراف_باسينود_أساس_نود": "pydantic_graph.basenode.BaseNode",
    "بيدانتيك_جراف_باسينود_أساس_نود_جلب_نود_يد": "pydantic_graph.basenode.BaseNode.get_node_id",
    "بيدانتيك_جراف_باسينود_أساس_نود_شغّل": "pydantic_graph.basenode.BaseNode.run",
    "بيدانتيك_جراف_باسينود_جراف_شغّل_كونتيكست": "pydantic_graph.basenode.GraphRunContext",
    "بيدانتيك_جراف_باسينود_نهاية": "pydantic_graph.basenode.End",
    "بيدانتيك_جراف_باسينود_يدج": "pydantic_graph.basenode.Edge",
    "بيدانتيك_جراف_جراف_بويلدير_اربط_عنصر": "pydantic_graph.graph_builder.JoinItem",
    "بيدانتيك_جراف_جراف_بويلدير_بويلد_ميرميد_جراف": "pydantic_graph.graph_builder.build_mermaid_graph",
    "بيدانتيك_جراف_جراف_بويلدير_جراف": "pydantic_graph.graph_builder.Graph",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير": "pydantic_graph.graph_builder.GraphBuilder",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف": "pydantic_graph.graph_builder.GraphBuilder.add",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف_ريتشابل": "pydantic_graph.graph_builder.GraphBuilder.add_reachable",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف_مابينج_يدج": "pydantic_graph.graph_builder.GraphBuilder.add_mapping_edge",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف_يدج": "pydantic_graph.graph_builder.GraphBuilder.add_edge",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_اربط": "pydantic_graph.graph_builder.GraphBuilder.join",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_بويلد": "pydantic_graph.graph_builder.GraphBuilder.build",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_تدفق": "pydantic_graph.graph_builder.GraphBuilder.stream",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_ديسيسيون": "pydantic_graph.graph_builder.GraphBuilder.decision",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_ستيب": "pydantic_graph.graph_builder.GraphBuilder.step",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_طابق": "pydantic_graph.graph_builder.GraphBuilder.match",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_طابق_نود": "pydantic_graph.graph_builder.GraphBuilder.match_node",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_نود": "pydantic_graph.graph_builder.GraphBuilder.node",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_يدج_فروم": "pydantic_graph.graph_builder.GraphBuilder.edge_from",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_تاسك": "pydantic_graph.graph_builder.GraphTask",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_تاسك_ريكويست": "pydantic_graph.graph_builder.GraphTaskRequest",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_تاسك_فروم_ريكويست": "pydantic_graph.graph_builder.GraphTask.from_request",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_تكرار": "pydantic_graph.graph_builder.Graph.iter",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_جلب_بارينت_فورك": "pydantic_graph.graph_builder.Graph.get_parent_fork",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_ريندير": "pydantic_graph.graph_builder.Graph.render",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل": "pydantic_graph.graph_builder.Graph.run",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_2": "pydantic_graph.graph_builder.GraphRun",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_التالي": "pydantic_graph.graph_builder.GraphRun.next",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_تزامن": "pydantic_graph.graph_builder.Graph.run_sync",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_وفيريد_التالي": "pydantic_graph.graph_builder.GraphRun.override_next",
    "بيدانتيك_جراف_جراف_بويلدير_جراف_هل_فينال_اربط": "pydantic_graph.graph_builder.Graph.is_final_join",
    "بيدانتيك_جراف_جراف_بويلدير_خطأ_ماركير": "pydantic_graph.graph_builder.ErrorMarker",
    "بيدانتيك_جراف_جراف_بويلدير_ميرميد_جراف": "pydantic_graph.graph_builder.MermaidGraph",
    "بيدانتيك_جراف_جراف_بويلدير_ميرميد_جراف_ريندير": "pydantic_graph.graph_builder.MermaidGraph.render",
    "بيدانتيك_جراف_جراف_بويلدير_ميرميد_نود": "pydantic_graph.graph_builder.MermaidNode",
    "بيدانتيك_جراف_جراف_بويلدير_ميرميد_يدج": "pydantic_graph.graph_builder.MermaidEdge",
    "بيدانتيك_جراف_جراف_بويلدير_نهاية_ماركير": "pydantic_graph.graph_builder.EndMarker",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون": "pydantic_graph.decision.Decision",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش": "pydantic_graph.decision.Decision.branch",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_2": "pydantic_graph.decision.DecisionBranch",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير": "pydantic_graph.decision.DecisionBranchBuilder",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_إلى": "pydantic_graph.decision.DecisionBranchBuilder.to",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_برودكاست": "pydantic_graph.decision.DecisionBranchBuilder.broadcast",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_ترانسفورم": "pydantic_graph.decision.DecisionBranchBuilder.transform",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_طبّق": "pydantic_graph.decision.DecisionBranchBuilder.map",
    "بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_لابيل": "pydantic_graph.decision.DecisionBranchBuilder.label",
    "بيدانتيك_جراف_ستيب_تدفق_فونكتيون": "pydantic_graph.step.StreamFunction",
    "بيدانتيك_جراف_ستيب_ستيب": "pydantic_graph.step.Step",
    "بيدانتيك_جراف_ستيب_ستيب_اس_نود": "pydantic_graph.step.Step.as_node",
    "بيدانتيك_جراف_ستيب_ستيب_فونكتيون": "pydantic_graph.step.StepFunction",
    "بيدانتيك_جراف_ستيب_ستيب_كونتيكست": "pydantic_graph.step.StepContext",
    "بيدانتيك_جراف_ستيب_ستيب_نود": "pydantic_graph.step.StepNode",
    "بيدانتيك_جراف_ستيب_ستيب_نود_شغّل": "pydantic_graph.step.StepNode.run",
    "بيدانتيك_جراف_ستيب_نود_ستيب": "pydantic_graph.step.NodeStep",
    "بيدانتيك_جراف_نود_أنواع_هل_ديستيناتيون": "pydantic_graph.node_types.is_destination",
    "بيدانتيك_جراف_نود_أنواع_هل_ساورك": "pydantic_graph.node_types.is_source",
    "بيدانتيك_جراف_نود_بدء_نود": "pydantic_graph.node.StartNode",
    "بيدانتيك_جراف_نود_فورك": "pydantic_graph.node.Fork",
    "بيدانتيك_جراف_نود_نهاية_نود": "pydantic_graph.node.EndNode",
    "بيدانتيك_جراف_وتيل_جلب_كالابل_اسم": "pydantic_graph.util.get_callable_name",
    "بيدانتيك_جراف_وتيل_سوم": "pydantic_graph.util.Some",
    "بيدانتيك_جراف_وتيل_نوع_يكسبريسيون": "pydantic_graph.util.TypeExpression",
    "بيدانتيك_جراف_وتيل_ونباك_نوع_يكسبريسيون": "pydantic_graph.util.unpack_type_expression",
    "بيدانتيك_جراف_يد_أنواع_جينيرات_بلاسيهولدير_نود_يد": "pydantic_graph.id_types.generate_placeholder_node_id",
    "بيدانتيك_جراف_يد_أنواع_ريبلاك_بلاسيهولدير_يد": "pydantic_graph.id_types.replace_placeholder_id",
    "بيدانتيك_جراف_يد_أنواع_فورك_ستاك_عنصر": "pydantic_graph.id_types.ForkStackItem",
    "بيدانتيك_جراف_يكسيبتيونس_جراف_بويلدينج_خطأ": "pydantic_graph.exceptions.GraphBuildingError",
    "بيدانتيك_جراف_يكسيبتيونس_جراف_رونتيم_خطأ": "pydantic_graph.exceptions.GraphRuntimeError",
    "بيدانتيك_جراف_يكسيبتيونس_جراف_سيتوب_خطأ": "pydantic_graph.exceptions.GraphSetupError",
    "بيدانتيك_جراف_يكسيبتيونس_جراف_فاليداتيون_خطأ": "pydantic_graph.exceptions.GraphValidationError",
    "بيدانتيك_جراف_يكسيبتيونس_ونسوبورتيد_يفينت_لوب_خطأ": "pydantic_graph.exceptions.UnsupportedEventLoopError",
}

PYDANTIC_GRAPH_CONSTS = {
    "بيدانتيك_جراف_باثس_TYPE_تشيكينج": "pydantic_graph.paths.TYPE_CHECKING",
    "بيدانتيك_جراف_جراف_بويلدير_TYPE_تشيكينج": "pydantic_graph.graph_builder.TYPE_CHECKING",
    "بيدانتيك_جراف_جراف_بويلدير_افتراضي_هيغليغت_CSS": "pydantic_graph.graph_builder.DEFAULT_HIGHLIGHT_CSS",
    "بيدانتيك_جراف_ديسيسيون_TYPE_تشيكينج": "pydantic_graph.decision.TYPE_CHECKING",
}

IMPORT_MODULES = ['pydantic_graph', 'pydantic_graph.basenode', 'pydantic_graph.decision', 'pydantic_graph.exceptions', 'pydantic_graph.graph_builder', 'pydantic_graph.id_types', 'pydantic_graph.join', 'pydantic_graph.node', 'pydantic_graph.node_types', 'pydantic_graph.parent_forks', 'pydantic_graph.paths', 'pydantic_graph.step', 'pydantic_graph.util']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_graph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_GRAPH_HELP = [
    "# pydantic_graph - مكتبة pydantic_graph للغة APL",
]

_PYDANTIC_GRAPH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_graph_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_GRAPH_CONSTS:
        return PYDANTIC_GRAPH_CONSTS[word]
    if word in PYDANTIC_GRAPH_FUNCS:
        return PYDANTIC_GRAPH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_GRAPH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_GRAPH_TOKEN.sub(_pydantic_graph_replace, text)
