/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
class Solution {
    int index = 0;

    public TreeNode buildTree(int[] preorder, int[] inorder) {
        return construct(preorder, inorder, 0, inorder.length - 1);
    }

    public TreeNode construct(int[] preorder, int[] inorder, int start, int end) {
        if(start > end)
            return null;

        int val = preorder[index++];
        TreeNode root = new TreeNode(val);

        int pos = start;

        for(int i = start; i <= end; i++) {
            if(inorder[i] == val) {
                pos = i;
                break;
            }
        }

        root.left = construct(preorder, inorder, start, pos - 1);
        root.right = construct(preorder, inorder, pos + 1, end);

        return root;
    }
}