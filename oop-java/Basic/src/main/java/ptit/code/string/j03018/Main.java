package ptit.code.string.j03018;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int test = sc.nextInt();

        while(test-- > 0) {
            String num = sc.next();
            System.out.println(div4(num));
        }

        sc.close();
    }

    public static int div4(String num) {
        if(num.length() <= 2) {
            int mod4 = Integer.parseInt(num) % 4;
            if(mod4 == 0) return 4;
            else return 0;
        }
        else {
            String tmp = num.substring(num.length() - 2);
            int mod4 = Integer.parseInt(tmp) % 4;
            if(mod4 == 0) return 4;
            else return 0;
        }
    }
}
