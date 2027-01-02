package ptit.code.vao_ra_file.j07006;

import java.io.*;
import java.util.ArrayList;

public class Main {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectInputStream ois = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA.in")));
        ArrayList<Integer> list = (ArrayList<Integer>) ois.readObject();
        ois.close();

        int[] cnt = new int[1001];
        for (int x : list) cnt[x] += 1;

        for (int i = 0; i < 1001; ++i) {
            if(cnt[i] > 0) {
                System.out.println(i + " " + cnt[i]);
            }
        }
    }
}
