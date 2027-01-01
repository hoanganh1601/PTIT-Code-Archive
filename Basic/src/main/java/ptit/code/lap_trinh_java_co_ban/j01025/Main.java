package ptit.code.lap_trinh_java_co_ban.j01025;

import java.util.Scanner;

public class Main {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int lx1 = sc.nextInt(), ly1 = sc.nextInt(), rx1 = sc.nextInt(), ry1 = sc.nextInt(); // rec 1
        int lx2 = sc.nextInt(), ly2 = sc.nextInt(), rx2 = sc.nextInt(), ry2 = sc.nextInt(); // rec 2

        int rightMaxx = Math.max(rx1, rx2), rightMaxy = Math.max(ry1, ry2);
        int leftMinx = Math.min(lx1, lx2), leftMiny = Math.min(ly1, ly2);

        int edge = Math.max(rightMaxx - leftMinx, rightMaxy - leftMiny);
        int res = edge * edge;
        System.out.print(res);

        sc.close();
    }
}
