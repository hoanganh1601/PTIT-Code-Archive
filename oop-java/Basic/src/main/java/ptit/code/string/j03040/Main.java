package ptit.code.string.j03040;

import java.util.Scanner;

public class Main {

    private static boolean tangChat(String s) {
        for (int i = 1; i < s.length(); ++i) {
            if (s.charAt(i) <= s.charAt(i - 1))
                return false;
        }
        return true;
    }

    private static boolean bangNhau(String s) {
        return s.charAt(0) == s.charAt(1)
                && s.charAt(1) == s.charAt(2)
                && s.charAt(3) == s.charAt(4);
    }

    private static boolean locPhat(String s) {
        for (char x : s.toCharArray()) {
            if (x != '6' && x != '8')
                return false;
        }
        return true;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();

        while (test-- > 0) {
            String s = sc.next().substring(5).replace(".", "");

            if (tangChat(s) || bangNhau(s) || locPhat(s))
                System.out.println("YES");
            else
                System.out.println("NO");
        }
    }
}
