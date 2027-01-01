package ptit.code.lap_trinh_java_co_ban.j01003;

import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        double a = sc.nextDouble(), b = sc.nextDouble();
        if(a == 0 && b == 0) {
            System.out.print("VSN");
        }
        else if(a == 0 && b != 0) {
            System.out.println("VN");
        }
        else {
            System.out.printf("%.2f", -b / a);
        }
    }
}
