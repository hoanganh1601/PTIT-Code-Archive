package ptit.code.string.j03025;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();
        while(test-- > 0) {
            String s = sc.next();
            if(check(s)) System.out.println("YES");
            else System.out.println("NO");
        }
    }

    public static boolean check(String s) {
        int left = 0, right = s.length() - 1;
        int cnt = 0;
        while(left < right) {
            if(s.charAt(left) != s.charAt(right)) ++cnt;
            ++left; --right;
            if(cnt >= 2) return false;
        }

        if(cnt == 1) return true;
        if(cnt == 0 && s.length() % 2 == 1) return true;

        return false;
    }
}
