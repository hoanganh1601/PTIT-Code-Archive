package ptit.code.vao_ra_file.j07078;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.Scanner;

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("STRING.in"));
        int test = Integer.parseInt(sc.nextLine());
        while(test-- > 0) {
            String p1 = sc.nextLine().trim();
            String search = sc.nextLine().trim();

            StringBuilder sb = new StringBuilder();
            int pos = p1.indexOf(search);
            while(pos != -1) {
                sb.append(pos + 1).append(" ");
                pos = p1.indexOf(search, pos + 1);
            }

            if(sb.length() > 0) System.out.println(sb);
        }

        sc.close();
    }
}
