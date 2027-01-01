package ptit.code.vao_ra_file.j07075;

import java.io.*;
import java.util.*;

class LichGiangDay implements Comparable<LichGiangDay> {
    private String maNhom, tenMon, tenGV, phong;
    private int thu, kip;

    public LichGiangDay(int id, String tenMon, int thu, int kip, String tenGV, String phong) {
        this.maNhom = String.format("HP%03d", id);
        this.tenMon = tenMon;
        this.thu = thu;
        this.kip = kip;
        this.tenGV = tenGV;
        this.phong = phong;
    }

    public String getTenGV() {
        return tenGV;
    }

    @Override
    public int compareTo(LichGiangDay o) {
        if (this.thu != o.thu)
            return Integer.compare(this.thu, o.thu);

        if (this.kip != o.kip)
            return Integer.compare(this.kip, o.kip);

        return this.tenGV.compareTo(o.tenGV);
    }

    @Override
    public String toString() {
        return maNhom + " " + tenMon + " " + thu + " " + kip + " " + phong;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc1 = new Scanner(new File("MONHOC.in"));
        Scanner sc2 = new Scanner(new File("LICHGD.in"));

        HashMap<String, String> map = new HashMap<>();
        ArrayList<LichGiangDay> list = new ArrayList<>();

        // Đọc file MONHOC.in
        int n = Integer.parseInt(sc1.nextLine());

        for (int i = 1; i <= n; ++i) {
            String ma = sc1.nextLine();
            String ten = sc1.nextLine();
            sc1.nextLine(); // Bỏ qua số tín chỉ

            map.put(ma, ten);
        }

        // Đọc file LICHGD.in
        int m = Integer.parseInt(sc2.nextLine());

        for (int i = 1; i <= m; ++i) {
            String ma = sc2.nextLine();
            int thu = Integer.parseInt(sc2.nextLine());
            int kip = Integer.parseInt(sc2.nextLine());
            String tenGV = sc2.nextLine();
            String phong = sc2.nextLine();

            list.add(new LichGiangDay(i, map.get(ma), thu, kip, tenGV, phong));
        }

        String query = sc2.nextLine();

        Collections.sort(list);

        System.out.println("LICH GIANG DAY GIANG VIEN " + query + ":");

        for (LichGiangDay x : list) {
            if (x.getTenGV().equals(query)) {
                System.out.println(x);
            }
        }

        sc1.close();
        sc2.close();
    }
}