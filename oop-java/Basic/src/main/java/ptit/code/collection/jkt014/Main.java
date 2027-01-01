package ptit.code.collection.jkt014;

import java.io.*;
import java.util.*;

public class Main {

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        int test = Integer.parseInt(br.readLine().trim());

        while (test-- > 0) {
            int n = Integer.parseInt(br.readLine().trim());

            int[] a = new int[n];
            StringTokenizer st = new StringTokenizer(br.readLine());

            for (int i = 0; i < n; ++i) {
                a[i] = Integer.parseInt(st.nextToken());
            }

            Stack<Integer> stack = new Stack<>();
            StringBuilder sb = new StringBuilder();

            for (int i = 0; i < n; ++i) {
                while (!stack.isEmpty() && a[stack.peek()] <= a[i]) {
                    stack.pop();
                }

                int left = stack.isEmpty() ? -1 : stack.peek();

                sb.append(i - left).append(" ");

                stack.push(i);
            }

            System.out.println(sb.toString().trim());
        }
    }
}
