Last updated: 2026-12-04

# مكتبة pydantic_graph للغة APL

مكتبة pydantic_graph للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydantic_graph`.

## التثبيت

```
عمار مكتبة تحميل pydantic_graph
```

أو من داخل مشروعك:

```apl
استورد pydantic_graph
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydantic_graph`، فلازم تكون متسطبة:

```
pip install pydantic-graph
```

## الكلمات اللي بتضيفها

**117 عنصراً عربياً** (الدوال: 113، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدانتيك_جراف_اربط_اربط` | `pydantic_graph.join.Join` | دالة |
| `بيدانتيك_جراف_اربط_اربط_اس_نود` | `pydantic_graph.join.Join.as_node` | دالة |
| `بيدانتيك_جراف_اربط_اربط_حالة` | `pydantic_graph.join.JoinState` | دالة |
| `بيدانتيك_جراف_اربط_اربط_ريدوك` | `pydantic_graph.join.Join.reduce` | دالة |
| `بيدانتيك_جراف_اربط_اربط_نود` | `pydantic_graph.join.JoinNode` | دالة |
| `بيدانتيك_جراف_اربط_اربط_نود_شغّل` | `pydantic_graph.join.JoinNode.run` | دالة |
| `بيدانتيك_جراف_اربط_ريدوسير_كونتيكست` | `pydantic_graph.join.ReducerContext` | دالة |
| `بيدانتيك_جراف_اربط_ريدوسير_كونتيكست_كانسيل_سيبلينج_تاسكس` | `pydantic_graph.join.ReducerContext.cancel_sibling_tasks` | دالة |
| `بيدانتيك_جراف_اربط_ريدوك_أول_قيمة` | `pydantic_graph.join.ReduceFirstValue` | دالة |
| `بيدانتيك_جراف_اربط_ريدوك_قائمة_ألحق` | `pydantic_graph.join.reduce_list_append` | دالة |
| `بيدانتيك_جراف_اربط_ريدوك_قائمة_مدّد` | `pydantic_graph.join.reduce_list_extend` | دالة |
| `بيدانتيك_جراف_اربط_ريدوك_قاموس_حدّث` | `pydantic_graph.join.reduce_dict_update` | دالة |
| `بيدانتيك_جراف_اربط_ريدوك_مجموع` | `pydantic_graph.join.reduce_sum` | دالة |
| `بيدانتيك_جراف_اربط_ريدوك_نول` | `pydantic_graph.join.reduce_null` | دالة |
| `بيدانتيك_جراف_اربط_سوبورتس_مجموع` | `pydantic_graph.join.SupportsSum` | دالة |
| `بيدانتيك_جراف_باثس_برودكاست_ماركير` | `pydantic_graph.paths.BroadcastMarker` | دالة |
| `بيدانتيك_جراف_باثس_ترانسفورم_فونكتيون` | `pydantic_graph.paths.TransformFunction` | دالة |
| `بيدانتيك_جراف_باثس_ترانسفورم_ماركير` | `pydantic_graph.paths.TransformMarker` | دالة |
| `بيدانتيك_جراف_باثس_ديستيناتيون_ماركير` | `pydantic_graph.paths.DestinationMarker` | دالة |
| `بيدانتيك_جراف_باثس_طبّق_ماركير` | `pydantic_graph.paths.MapMarker` | دالة |
| `بيدانتيك_جراف_باثس_لابيل_ماركير` | `pydantic_graph.paths.LabelMarker` | دالة |
| `بيدانتيك_جراف_باثس_مسار` | `pydantic_graph.paths.Path` | دالة |
| `بيدانتيك_جراف_باثس_مسار_بويلدير` | `pydantic_graph.paths.PathBuilder` | دالة |
| `بيدانتيك_جراف_باثس_مسار_بويلدير_إلى` | `pydantic_graph.paths.PathBuilder.to` | دالة |
| `بيدانتيك_جراف_باثس_مسار_بويلدير_برودكاست` | `pydantic_graph.paths.PathBuilder.broadcast` | دالة |
| `بيدانتيك_جراف_باثس_مسار_بويلدير_ترانسفورم` | `pydantic_graph.paths.PathBuilder.transform` | دالة |
| `بيدانتيك_جراف_باثس_مسار_بويلدير_طبّق` | `pydantic_graph.paths.PathBuilder.map` | دالة |
| `بيدانتيك_جراف_باثس_مسار_بويلدير_لابيل` | `pydantic_graph.paths.PathBuilder.label` | دالة |
| `بيدانتيك_جراف_باثس_يدج_مسار` | `pydantic_graph.paths.EdgePath` | دالة |
| `بيدانتيك_جراف_باثس_يدج_مسار_بويلدير` | `pydantic_graph.paths.EdgePathBuilder` | دالة |
| `بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_إلى` | `pydantic_graph.paths.EdgePathBuilder.to` | دالة |
| `بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_برودكاست` | `pydantic_graph.paths.EdgePathBuilder.broadcast` | دالة |
| `بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_ترانسفورم` | `pydantic_graph.paths.EdgePathBuilder.transform` | دالة |
| `بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_طبّق` | `pydantic_graph.paths.EdgePathBuilder.map` | دالة |
| `بيدانتيك_جراف_باثس_يدج_مسار_بويلدير_لابيل` | `pydantic_graph.paths.EdgePathBuilder.label` | دالة |
| `بيدانتيك_جراف_بارينت_فوركس_بارينت_فورك` | `pydantic_graph.parent_forks.ParentFork` | دالة |
| `بيدانتيك_جراف_بارينت_فوركس_بارينت_فورك_فيندير` | `pydantic_graph.parent_forks.ParentForkFinder` | دالة |
| `بيدانتيك_جراف_بارينت_فوركس_بارينت_فورك_فيندير_جد_بارينت_فورك` | `pydantic_graph.parent_forks.ParentForkFinder.find_parent_fork` | دالة |
| `بيدانتيك_جراف_باسينود_أساس_نود` | `pydantic_graph.basenode.BaseNode` | دالة |
| `بيدانتيك_جراف_باسينود_أساس_نود_جلب_نود_يد` | `pydantic_graph.basenode.BaseNode.get_node_id` | دالة |
| `بيدانتيك_جراف_باسينود_أساس_نود_شغّل` | `pydantic_graph.basenode.BaseNode.run` | دالة |
| `بيدانتيك_جراف_باسينود_جراف_شغّل_كونتيكست` | `pydantic_graph.basenode.GraphRunContext` | دالة |
| `بيدانتيك_جراف_باسينود_نهاية` | `pydantic_graph.basenode.End` | دالة |
| `بيدانتيك_جراف_باسينود_يدج` | `pydantic_graph.basenode.Edge` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_اربط_عنصر` | `pydantic_graph.graph_builder.JoinItem` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_بويلد_ميرميد_جراف` | `pydantic_graph.graph_builder.build_mermaid_graph` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف` | `pydantic_graph.graph_builder.Graph` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير` | `pydantic_graph.graph_builder.GraphBuilder` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف` | `pydantic_graph.graph_builder.GraphBuilder.add` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف_ريتشابل` | `pydantic_graph.graph_builder.GraphBuilder.add_reachable` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف_مابينج_يدج` | `pydantic_graph.graph_builder.GraphBuilder.add_mapping_edge` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_أضف_يدج` | `pydantic_graph.graph_builder.GraphBuilder.add_edge` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_اربط` | `pydantic_graph.graph_builder.GraphBuilder.join` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_بويلد` | `pydantic_graph.graph_builder.GraphBuilder.build` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_تدفق` | `pydantic_graph.graph_builder.GraphBuilder.stream` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_ديسيسيون` | `pydantic_graph.graph_builder.GraphBuilder.decision` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_ستيب` | `pydantic_graph.graph_builder.GraphBuilder.step` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_طابق` | `pydantic_graph.graph_builder.GraphBuilder.match` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_طابق_نود` | `pydantic_graph.graph_builder.GraphBuilder.match_node` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_نود` | `pydantic_graph.graph_builder.GraphBuilder.node` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_بويلدير_يدج_فروم` | `pydantic_graph.graph_builder.GraphBuilder.edge_from` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_تاسك` | `pydantic_graph.graph_builder.GraphTask` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_تاسك_ريكويست` | `pydantic_graph.graph_builder.GraphTaskRequest` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_تاسك_فروم_ريكويست` | `pydantic_graph.graph_builder.GraphTask.from_request` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_تكرار` | `pydantic_graph.graph_builder.Graph.iter` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_جلب_بارينت_فورك` | `pydantic_graph.graph_builder.Graph.get_parent_fork` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_ريندير` | `pydantic_graph.graph_builder.Graph.render` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل` | `pydantic_graph.graph_builder.Graph.run` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_2` | `pydantic_graph.graph_builder.GraphRun` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_التالي` | `pydantic_graph.graph_builder.GraphRun.next` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_تزامن` | `pydantic_graph.graph_builder.Graph.run_sync` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_شغّل_وفيريد_التالي` | `pydantic_graph.graph_builder.GraphRun.override_next` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_جراف_هل_فينال_اربط` | `pydantic_graph.graph_builder.Graph.is_final_join` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_خطأ_ماركير` | `pydantic_graph.graph_builder.ErrorMarker` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_ميرميد_جراف` | `pydantic_graph.graph_builder.MermaidGraph` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_ميرميد_جراف_ريندير` | `pydantic_graph.graph_builder.MermaidGraph.render` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_ميرميد_نود` | `pydantic_graph.graph_builder.MermaidNode` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_ميرميد_يدج` | `pydantic_graph.graph_builder.MermaidEdge` | دالة |
| `بيدانتيك_جراف_جراف_بويلدير_نهاية_ماركير` | `pydantic_graph.graph_builder.EndMarker` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون` | `pydantic_graph.decision.Decision` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش` | `pydantic_graph.decision.Decision.branch` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_2` | `pydantic_graph.decision.DecisionBranch` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير` | `pydantic_graph.decision.DecisionBranchBuilder` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_إلى` | `pydantic_graph.decision.DecisionBranchBuilder.to` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_برودكاست` | `pydantic_graph.decision.DecisionBranchBuilder.broadcast` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_ترانسفورم` | `pydantic_graph.decision.DecisionBranchBuilder.transform` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_طبّق` | `pydantic_graph.decision.DecisionBranchBuilder.map` | دالة |
| `بيدانتيك_جراف_ديسيسيون_ديسيسيون_برانتش_بويلدير_لابيل` | `pydantic_graph.decision.DecisionBranchBuilder.label` | دالة |
| `بيدانتيك_جراف_ستيب_تدفق_فونكتيون` | `pydantic_graph.step.StreamFunction` | دالة |
| `بيدانتيك_جراف_ستيب_ستيب` | `pydantic_graph.step.Step` | دالة |
| `بيدانتيك_جراف_ستيب_ستيب_اس_نود` | `pydantic_graph.step.Step.as_node` | دالة |
| `بيدانتيك_جراف_ستيب_ستيب_فونكتيون` | `pydantic_graph.step.StepFunction` | دالة |
| `بيدانتيك_جراف_ستيب_ستيب_كونتيكست` | `pydantic_graph.step.StepContext` | دالة |
| `بيدانتيك_جراف_ستيب_ستيب_نود` | `pydantic_graph.step.StepNode` | دالة |
| `بيدانتيك_جراف_ستيب_ستيب_نود_شغّل` | `pydantic_graph.step.StepNode.run` | دالة |
| `بيدانتيك_جراف_ستيب_نود_ستيب` | `pydantic_graph.step.NodeStep` | دالة |
| `بيدانتيك_جراف_نود_أنواع_هل_ديستيناتيون` | `pydantic_graph.node_types.is_destination` | دالة |
| `بيدانتيك_جراف_نود_أنواع_هل_ساورك` | `pydantic_graph.node_types.is_source` | دالة |
| `بيدانتيك_جراف_نود_بدء_نود` | `pydantic_graph.node.StartNode` | دالة |
| `بيدانتيك_جراف_نود_فورك` | `pydantic_graph.node.Fork` | دالة |
| `بيدانتيك_جراف_نود_نهاية_نود` | `pydantic_graph.node.EndNode` | دالة |
| `بيدانتيك_جراف_وتيل_جلب_كالابل_اسم` | `pydantic_graph.util.get_callable_name` | دالة |
| `بيدانتيك_جراف_وتيل_سوم` | `pydantic_graph.util.Some` | دالة |
| `بيدانتيك_جراف_وتيل_نوع_يكسبريسيون` | `pydantic_graph.util.TypeExpression` | دالة |
| `بيدانتيك_جراف_وتيل_ونباك_نوع_يكسبريسيون` | `pydantic_graph.util.unpack_type_expression` | دالة |
| `بيدانتيك_جراف_يد_أنواع_جينيرات_بلاسيهولدير_نود_يد` | `pydantic_graph.id_types.generate_placeholder_node_id` | دالة |
| `بيدانتيك_جراف_يد_أنواع_ريبلاك_بلاسيهولدير_يد` | `pydantic_graph.id_types.replace_placeholder_id` | دالة |
| `بيدانتيك_جراف_يد_أنواع_فورك_ستاك_عنصر` | `pydantic_graph.id_types.ForkStackItem` | دالة |
| `بيدانتيك_جراف_يكسيبتيونس_جراف_بويلدينج_خطأ` | `pydantic_graph.exceptions.GraphBuildingError` | دالة |
| `بيدانتيك_جراف_يكسيبتيونس_جراف_رونتيم_خطأ` | `pydantic_graph.exceptions.GraphRuntimeError` | دالة |
| `بيدانتيك_جراف_يكسيبتيونس_جراف_سيتوب_خطأ` | `pydantic_graph.exceptions.GraphSetupError` | دالة |
| `بيدانتيك_جراف_يكسيبتيونس_جراف_فاليداتيون_خطأ` | `pydantic_graph.exceptions.GraphValidationError` | دالة |
| `بيدانتيك_جراف_يكسيبتيونس_ونسوبورتيد_يفينت_لوب_خطأ` | `pydantic_graph.exceptions.UnsupportedEventLoopError` | دالة |
| `بيدانتيك_جراف_باثس_TYPE_تشيكينج` | `pydantic_graph.paths.TYPE_CHECKING` | ثابت |
| `بيدانتيك_جراف_جراف_بويلدير_TYPE_تشيكينج` | `pydantic_graph.graph_builder.TYPE_CHECKING` | ثابت |
| `بيدانتيك_جراف_جراف_بويلدير_افتراضي_هيغليغت_CSS` | `pydantic_graph.graph_builder.DEFAULT_HIGHLIGHT_CSS` | ثابت |
| `بيدانتيك_جراف_ديسيسيون_TYPE_تشيكينج` | `pydantic_graph.decision.TYPE_CHECKING` | ثابت |
