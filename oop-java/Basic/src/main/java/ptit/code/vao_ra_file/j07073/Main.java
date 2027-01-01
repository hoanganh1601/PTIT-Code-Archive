package ptit.code.vao_ra_file.j07073;

import java.io.*;
import java.util.*;

class MonHoc implements Comparable<MonHoc> {
    private String ma, ten, lyThuyet, thucHanh;
    private int tinChi;

    public MonHoc(String ma, String ten, int tinChi,
                  String lyThuyet, String thucHanh) {
        this.ma = ma;
        this.ten = ten;
        this.tinChi = tinChi;
        this.lyThuyet = lyThuyet;
        this.thucHanh = thucHanh;
    }

    public boolean thucHanhOnline() {
        return !thucHanh.equals("Truc tiep");
    }

    @Override
    public int compareTo(MonHoc other) {
        return this.ma.compareTo(other.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + tinChi + " " + lyThuyet + " " + thucHanh;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc = new Scanner(new File("MONHOC.in"));

        int n = Integer.parseInt(sc.nextLine().trim());
        ArrayList<MonHoc> ds = new ArrayList<>();

        for (int i = 0; i < n; ++i) {
            String ma = sc.nextLine().trim();
            String ten = sc.nextLine().trim();
            int tinChi = Integer.parseInt(sc.nextLine().trim());
            String lyThuyet = sc.nextLine().trim();
            String thucHanh = sc.nextLine().trim();

            MonHoc mh = new MonHoc(ma, ten, tinChi, lyThuyet, thucHanh);

            if (mh.thucHanhOnline()) {
                ds.add(mh);
            }
        }

        sc.close();

        Collections.sort(ds);

        for (MonHoc mh : ds) {
            System.out.println(mh);
        }
    }
}
