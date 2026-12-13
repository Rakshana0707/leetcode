
class Solution {
    public String removeKdigits(String num, int k) {

        Stack<Character> st = new Stack<>();

        for(int i = 0; i < num.length(); i++) {

            char ch = num.charAt(i);

            while(!st.isEmpty() && k > 0 && st.peek() > ch) {
                st.pop();
                k--;
            }

            st.push(ch);
        }

        while(k > 0) {
            st.pop();
            k--;
        }

        String ans = "";

        while(!st.isEmpty()) {
            ans = st.pop() + ans;
        }

        int i = 0;

        while(i < ans.length() && ans.charAt(i) == '0') {
            i++;
        }

        ans = ans.substring(i);

        if(ans.length() == 0) {
            return "0";
        }

        return ans;
    }
}
