package ptit.code.lap_trinh_java_co_ban.j01016;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String num = sc.next();

        int cnt47 = 0;
        for (int i = 0; i < num.length(); ++i) {
            if(num.charAt(i) == '4' || num.charAt(i) == '7') ++cnt47;
        }

        if(cnt47 == 4 || cnt47 == 7) {
            System.out.println("YES");
        }
        else {
            System.out.println("NO");
        }
    }
}
