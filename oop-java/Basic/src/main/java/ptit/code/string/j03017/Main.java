package ptit.code.string.j03017;

import java.util.Scanner;
import java.util.Stack;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        sc.nextLine();

        while(test-- > 0) {
            String num = sc.nextLine();
            Stack<Integer> st = new Stack<>(); // store index

            for (int i = 0; i < num.length(); ++i){
                st.push(i);
                int sz = st.size();

                if(sz >= 3 && num.charAt(st.get(sz - 3)) == '1'
                        && num.charAt(st.get(sz - 2)) == '0' && num.charAt(st.get(sz - 1)) == '0') {
                    st.pop(); st.pop(); st.pop();
                }
            }

            int maxLen = -1;
            int prev = -1;

            for (int index : st) {
                maxLen = Math.max(maxLen, index - prev - 1);
                prev = index;
            }

            maxLen = Math.max(maxLen, num.length() - prev - 1);

            System.out.println(maxLen);
        }

        sc.close();
    }
}
