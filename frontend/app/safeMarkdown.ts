/** Allow only HTML line breaks in Markdown; all other raw HTML is discarded.
 * This operates on the Markdown syntax tree, never via innerHTML. */
type MarkdownNode = {type: string; value?: string; children?: MarkdownNode[]};
export function safeLineBreaks() {
  return (tree: MarkdownNode) => {
    function visit(node: MarkdownNode) {
      if (!node.children) return;
      node.children = node.children.flatMap(child => {
        if (child.type === 'html') {
          return /^<br\s*\/?>$/i.test((child.value || '').trim()) ? [{type: 'break'}] : [];
        }
        visit(child);
        return [child];
      });
    }
    visit(tree);
  };
}
