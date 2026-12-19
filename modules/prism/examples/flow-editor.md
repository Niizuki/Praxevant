# Flow editor

This example accompanies the [Prism v0.2 specification](../specification/README.md).

A workflow editor's approved graph surface renders nodes and links from graph coordinates and exposes typed selection and connection events. Its accessible graph view supports equivalent selection and connection. The application uses the shared menu anchored to the selected node. An approved link drawing surface does not authorize recreating that menu's normal rendering or navigation.

If a remote edit deletes the focused node, the editor moves focus to a meaningful surviving target, such as a neighboring node or the graph outline. If revision 9 has been accepted as current and the service contract identifies revision 8 as superseded, a delayed revision 8 cannot replace revision 9 in the live graph. The editor can still show revision 8 in a labeled history view.

Evidence for the integrated editor could trace approved graph and generated inspector components to their respective enforcement boundaries, exercise selecting and connecting nodes in both views, and verify focus recovery after a node disappears. A service scenario could deliver the revisions out of order and check both the live graph and the history view. These checks complement the declared scope and evidence requirements in [§10 of the specification](../specification/conformance.md#10-conformance).
