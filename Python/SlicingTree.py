class SlicingNode:

    def __init__(
        self,
        node_type="leaf",
        label=None,
        width=0,
        height=0,
        left=None,
        right=None,
    ):
        self.node_type = node_type
        self.label = label
        self.min_w = width
        self.min_h = height
        self.left = left
        self.right = right
        self.w = 0
        self.h = 0
        self.x = 0
        self.y = 0


class SlicingFloorPlan:

    def __init__(self, label="A", min_width=1, min_height=1):
        self.root = SlicingNode(
            node_type="leaf", label=label, width=min_width, height=min_height
        )

    def _find(self, node, label):
        if not node:
            return None
        if node.node_type == "leaf":
            return node if node.label == label else None
        return self._find(node.left, label) or self._find(node.right, label)

    def decompose_horizontal(self, label, top_label, bottom_label):
        node = self._find(self.root, label)
        if not node:
            return
        node.node_type = "horizontal"
        node.left = SlicingNode(
            "leaf", label=top_label, width=node.min_w, height=node.min_h / 2
        )
        node.right = SlicingNode(
            "leaf", label=bottom_label, width=node.min_w, height=node.min_h / 2
        )
        node.label = None

    def decompose_vertical(self, label, left_label, right_label):
        node = self._find(self.root, label)
        if not node:
            return
        node.node_type = "vertical"
        node.left = SlicingNode(
            "leaf", left_label, width=node.min_w / 2, height=node.min_h
        )
        node.right = SlicingNode(
            "leaf", right_label, width=node.min_w / 2, height=node.min_h
        )
        node.label = None

    def assign_dimensions(self, label, min_width, min_height):
        node = self._find(self.root, label)
        if node:
            node.min_w = min_width
            node.min_h = min_height

    def compact(self, node=None):
        if node is None:
            node = self.root

        if node.node_type == "leaf":
            node.w, node.h = node.min_w, node.min_h
            return node.w, node.h

        lw, lh = self.compact(node.left)
        rw, rh = self.compact(node.right)

        if node.node_type == "horizontal":
            node.w = max(lw, rw)
            node.h = lh + rh
        elif node.node_type == "vertical":
            node.w = lw + rw
            node.h = max(lh, rh)

        return node.w, node.h

    def draw_slicing_tree(self, node=None, prefix="", is_left=True):
        if node is None:
            node = self.root

        if node.right:
            self.draw_slicing_tree(
                node.right, prefix + ("│   " if is_left else "    "), False
            )

        symbol = (
            "-"
            if node.node_type == "horizontal"
            else ("|" if node.node_type == "vertical" else node.label)
        )
        print(prefix + ("└── " if is_left else "┌── ") + symbol)

        if node.left:
            self.draw_slicing_tree(
                node.left, prefix + ("    " if is_left else "│   "), True
            )

    def _set_coords(self, node, x=0, y=0):
        node.x, node.y = x, y
        if node.node_type == "horizontal":
            self._set_coords(node.left, x, y)
            self._set_coords(node.right, x, y + node.left.h)
        elif node.node_type == "vertical":
            self._set_coords(node.left, x, y)
            self._set_coords(node.right, x + node.left.w, y)

    def compact_and_draw(self):
        self.compact()
        self._set_coords(self.root)

        print(f"Total Floor Plan Size: {self.root.w} x {self.root.h}\n")
        print("Rectangles:")

        def print_leaves(node):
            if node.node_type == "leaf":
                print(
                    f"Rect {node.label}: x={node.x}, y={node.y}, w={node.w}, h={node.h}"
                )
            else:
                print_leaves(node.left)
                print_leaves(node.right)

        print_leaves(self.root)


# Quick Test
plan = SlicingFloorPlan("ROOT")

plan.decompose_horizontal("ROOT", "TOP", "BOTTOM")
plan.decompose_vertical("TOP", "E", "F")
plan.decompose_vertical("BOTTOM", "A", "RIGHT")
plan.decompose_horizontal("RIGHT", "CENTER", "B")
plan.decompose_vertical("CENTER", "C", "D")

plan.assign_dimensions("A", 2, 8)
plan.assign_dimensions("B", 6, 2)
plan.assign_dimensions("C", 3, 5)
plan.assign_dimensions("D", 3, 5)
plan.assign_dimensions("E", 4, 3)
plan.assign_dimensions("F", 4, 3)

print("Tree:")
plan.draw_slicing_tree()
print("\nFloor Plan Layout:")
plan.compact_and_draw()