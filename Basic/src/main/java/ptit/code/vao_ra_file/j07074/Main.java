package ptit.code.vao_ra_file.j07074;

import java.io.*;
import java.util.*;

class LichDay implements Comparable<LichDay> {
    private String maNhom, maMon, giangVien, phong;
    private int thu, kip;

    public LichDay(int id, String maMon, int thu, int kip, String giangVien, String phong) {
        this.maNhom = String.format("HP%03d", id);
        this.maMon = maMon;
        this.thu = thu;
        this.kip = kip;
        this.giangVien = giangVien;
        this.phong = phong;
    }

    public String getMaMon() {
        return maMon;
    }

    @Override
    public int compareTo(LichDay other) {
        if (this.thu != other.thu) {
            return Integer.compare(this.thu, other.thu);
        }

        if (this.kip != other.kip) {
            return Integer.compare(this.kip, other.kip);
        }

        return this.giangVien.compareTo(other.giangVien);
    }

    @Override
    public String toString() {
        return maNhom + " " + thu + " " + kip + " " + giangVien + " " + phong;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        HashMap<String, String> monHoc = new HashMap<>();
        ArrayList<LichDay> ds = new ArrayList<>();

        // Đọc file MONHOC.in
        Scanner sc1 = new Scanner(new File("MONHOC.in"));

        int n = Integer.parseInt(sc1.nextLine().trim());

        for (int i = 0; i < n; ++i) {
            String ma = sc1.nextLine().trim();
            String ten = sc1.nextLine().trim();
            sc1.nextLine();

            monHoc.put(ma, ten);
        }

        sc1.close();

        // Đọc file LICHGD.in
        Scanner sc2 = new Scanner(new File("LICHGD.in"));

        int m = Integer.parseInt(sc2.nextLine().trim());

        for (int i = 1; i <= m; ++i) {
            String maMon = sc2.nextLine().trim();
            int thu = Integer.parseInt(sc2.nextLine().trim());
            int kip = Integer.parseInt(sc2.nextLine().trim());
            String giangVien = sc2.nextLine().trim();
            String phong = sc2.nextLine().trim();

            ds.add(new LichDay(i, maMon, thu, kip, giangVien, phong));
        }

        String maCanTim = sc2.nextLine().trim();

        sc2.close();

        // Lọc theo mã môn
        ds.removeIf(x -> !x.getMaMon().equals(maCanTim));

        Collections.sort(ds);

        System.out.println("LICH GIANG DAY MON " + monHoc.get(maCanTim) + ":");

        for (LichDay x : ds) {
            System.out.println(x);
        }
    }
}
