package ptit.code.string.j03021;

import java.util.Scanner;

public class Main {
    private static int[] keypad = {
            2, 2, 2,
            3, 3, 3,
            4, 4, 4,
            5, 5, 5,
            6, 6, 6,
            7, 7, 7, 7,
            8, 8, 8,
            9, 9, 9, 9,
    };

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();
        while(test-- > 0) {
            String s = sc.next().toUpperCase();
            StringBuilder sb = new StringBuilder();

            for (int i = 0; i < s.length(); ++i) {
                char tmp = s.charAt(i);
                sb.append(keypad[tmp - 'A']);
            }

            String tmp = sb.toString();
            if(check(tmp)) System.out.println("YES");
            else System.out.println("NO");
        }

        sc.close();
    }

    public static boolean check(String s) {
        int left = 0, right = s.length() - 1;
        while(left < right) {
            if(s.charAt(left) != s.charAt(right)) return false;
            ++left; --right;
        }
        return true;
    }
}
