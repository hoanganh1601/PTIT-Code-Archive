package ptit.code.lap_trinh_java_co_ban.j01017;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            String num = sc.next();
            boolean valid = true;

            for (int i = 1; i < num.length(); ++i) {
                if(Math.abs(num.charAt(i) - num.charAt(i - 1)) != 1) {
                    valid = false;
                    break;
                }
            }

            if(valid) System.out.println("YES");
            else System.out.println("NO");
        }
    }
}
