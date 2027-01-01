package ptit.code.string.j03036;

import java.util.Scanner;

public class Main {

    private static int solve(String[] s) {
        int n = s.length;
        int len = s[0].length();
        int ans = Integer.MAX_VALUE;

        String tmp = s[0] + s[0];

        for (int i = 0; i < len; ++i) {
            String target = tmp.substring(i, i + len);
            int sum = 0;

            for (int j = 0; j < n; ++j) {
                int pos = (s[j] + s[j]).indexOf(target);

                if (pos == -1) return -1;

                sum += pos;
            }

            ans = Math.min(ans, sum);
        }

        return ans;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        String[] s = new String[n];

        for (int i = 0; i < n; ++i) {
            s[i] = sc.next();
        }

        System.out.println(solve(s));
    }
}
