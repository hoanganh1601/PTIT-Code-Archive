package ptit.code.vao_ra_file.j07085;

import java.io.*;
import java.util.ArrayList;

public class Main {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectInputStream ois = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA.in")));
        ArrayList<String> arr = (ArrayList<String>) ois.readObject();
        ois.close();

        for(String tmp : arr) {
            StringBuilder sb = new StringBuilder();
            int sum = 0;

            for (char x : tmp.toCharArray()) {
                if(Character.isDigit(x)) {
                    if(sb.length() == 0 && x == '0') continue;

                    sum += (x - '0');
                    sb.append(x);
                }
            }

            if(sb.length() == 0) sb.append("0");
            System.out.println(sb + " " + sum);
        }
    }
}
