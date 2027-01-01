package ptit.code.vao_ra_file.j07012;

import java.io.*;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.StringTokenizer;

public class Main {
    public static void main(String[] args) throws IOException, ClassNotFoundException {
        ObjectInputStream ois = new ObjectInputStream(new BufferedInputStream(new FileInputStream("DATA.in")));
        ArrayList<String> arr = (ArrayList<String>) ois.readObject();
        ois.close();

        String dau = " \t,.?!:;()-/";
        HashMap<String, Integer> map = new HashMap<>();
        for (String tmp : arr) {
            String line = tmp.trim().toLowerCase();

            StringTokenizer st = new StringTokenizer(line, dau);
            while(st.hasMoreTokens()) {
                String x = st.nextToken();
                if(x.matches("[a-z0-9]+")) {
                    map.put(x, map.getOrDefault(x, 0) + 1);
                }
            }
        }

        ArrayList<String> tmp = new ArrayList<>(map.keySet());
        Collections.sort(tmp, (a, b)->{
            Integer fa = map.get(a);
            Integer fb = map.get(b);
            if(!fa.equals(fb)) return Integer.compare(fb, fa);
            return a.compareTo(b);
        });

        for (String x : tmp) {
            System.out.println(x + " " + map.get(x));
        }
    }
}
