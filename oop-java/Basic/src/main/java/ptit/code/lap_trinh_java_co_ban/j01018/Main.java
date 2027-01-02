package ptit.code.lap_trinh_java_co_ban.j01018;

import java.util.Scanner;

public class Main {

    private static boolean checkValid(String num) {
        int total = (num.charAt(0) - '0');

        for (int i = 1; i < num.length(); ++i) {
            if(Math.abs(num.charAt(i) - num.charAt(i - 1)) != 2) return false;
            total += (num.charAt(i) - '0');
        }

        return total % 10 == 0;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            String num = sc.next();
            if(checkValid(num)) System.out.println("YES");
            else System.out.println("NO");
        }
    }
}