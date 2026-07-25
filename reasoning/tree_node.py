from dataclasses import dataclass, field


@dataclass
class TreeNode:

    name: str

    value: str

    children: list["TreeNode"] = field(default_factory=list)