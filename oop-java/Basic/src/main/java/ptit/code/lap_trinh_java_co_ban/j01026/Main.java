package ptit.code.lap_trinh_java_co_ban.j01026;

import java.util.Scanner;

public class Main {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int test = sc.nextInt();
        while(test--  > 0) {
            int num = sc.nextInt();
            int tmp = (int)Math.sqrt((double)num);

            if(tmp * tmp == num) System.out.println("YES");
            else System.out.println("NO");
        }

        sc.close();
    }
}
