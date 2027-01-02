package ptit.code.lap_trinh_java_co_ban.j01023;

import java.util.Scanner;

public class Main {

    static private boolean ok;
    static private char[] x;
    static private char[] c = {'+', '-', '*', '/'};
    static private String s;

    private static boolean checkValid() {
        int a = (int)(x[0] - '0') * 10 + (int)(x[1] - '0');
        int b = (int)(x[5] - '0') * 10 + (int)(x[6] - '0');
        int c = (int)(x[10] - '0') * 10 + (int)(x[11] - '0');

        if(x[3] == '+') return a + b == c;
        else if(x[3] == '-') return a - b == c;
        else if(x[3] == '*') return a * b == c;
        else {
            if(a % b != 0) return false;
            return a / b == c;
        }
    }

    private static void Try(int pos) {
        if(ok) return;

        if(pos == s.length()) {
            if(checkValid()) {
                for (int i = 0; i < s.length(); ++i) {
                    System.out.print(x[i]);
                }
                System.out.println();
                ok = true;
            }
            return;
        }

        if(x[pos] != '?') Try(pos + 1);

        else if(pos == 3) {
            for (int i = 0; i < 4; ++i) {
                x[pos] = c[i];
                Try(pos + 1);
                x[pos] = '?';
            }
        }

        else {
            for (int i = 0; i <= 9; ++i) {
                if(i == 0 & (pos == 0 || pos == 5 || pos == 10)) continue;
                x[pos] = (char) (i + '0');
                Try(pos + 1);
                x[pos] = '?';
            }
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        sc.nextLine();

        while(test-- > 0) {
            ok = false;
            s = sc.nextLine();

            x = s.toCharArray();
            Try(0);

            if(!ok) System.out.println("WRONG PROBLEM!");
        }

        sc.close();
    }
}
