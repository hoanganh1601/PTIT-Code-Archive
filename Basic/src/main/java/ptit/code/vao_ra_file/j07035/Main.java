package ptit.code.vao_ra_file.j07035;

import java.io.*;
import java.util.*;

class SinhVien {
    private String ma, ten, lop, email;

    public SinhVien(String ma, String ten, String lop, String email) {
        this.ma = ma;
        this.ten = normalize(ten);
        this.lop = lop;
        this.email = email;
    }

    private String normalize(String s) {
        String[] words = s.trim().toLowerCase().split("\\s+");
        StringBuilder sb = new StringBuilder();

        for (String x : words) {
            sb.append(Character.toUpperCase(x.charAt(0)))
                    .append(x.substring(1))
                    .append(" ");
        }

        return sb.toString().trim();
    }

    public String getMa() {
        return ma;
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + lop;
    }
}

class MonHoc {
    private String ma, ten;
    private int soTin;

    public MonHoc(String ma, String ten, int soTin) {
        this.ma = ma;
        this.ten = ten;
        this.soTin = soTin;
    }

    public String getMa() {
        return ma;
    }

    public String getTen() {
        return ten;
    }
}

class BangDiem implements Comparable<BangDiem> {
    private SinhVien sv;
    private MonHoc mh;
    private String diem;

    public BangDiem(SinhVien sv, MonHoc mh, String diem) {
        this.sv = sv;
        this.mh = mh;
        this.diem = diem;
    }

    public String getMaMon() {
        return mh.getMa();
    }

    @Override
    public int compareTo(BangDiem o) {
        int cmp = Double.compare(
                Double.parseDouble(o.diem),
                Double.parseDouble(this.diem)
        );

        if (cmp != 0) return cmp;

        return this.sv.getMa().compareTo(o.sv.getMa());
    }

    @Override
    public String toString() {
        return sv + " " + diem;
    }
}

public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc1 = new Scanner(new File("SINHVIEN.in"));
        Scanner sc2 = new Scanner(new File("MONHOC.in"));
        Scanner sc3 = new Scanner(new File("BANGDIEM.in"));

        HashMap<String, SinhVien> mapSV = new HashMap<>();
        HashMap<String, MonHoc> mapMH = new HashMap<>();
        ArrayList<BangDiem> arr = new ArrayList<>();

        // Doc file SINHVIEN.in
        int n = Integer.parseInt(sc1.nextLine());

        for (int i = 0; i < n; ++i) {
            SinhVien sv = new SinhVien(
                    sc1.nextLine(),
                    sc1.nextLine(),
                    sc1.nextLine(),
                    sc1.nextLine()
            );

            mapSV.put(sv.getMa(), sv);
        }

        // Doc file MONHOC.in
        int m = Integer.parseInt(sc2.nextLine());

        for (int i = 0; i < m; ++i) {
            MonHoc mh = new MonHoc(
                    sc2.nextLine(),
                    sc2.nextLine(),
                    Integer.parseInt(sc2.nextLine())
            );

            mapMH.put(mh.getMa(), mh);
        }

        // Doc file BANGDIEM.in
        int k = sc3.nextInt();

        for (int i = 0; i < k; ++i) {
            String maSV = sc3.next();
            String maMH = sc3.next();
            String diem = sc3.next();

            arr.add(new BangDiem(
                    mapSV.get(maSV),
                    mapMH.get(maMH),
                    diem
            ));
        }

        Collections.sort(arr);

        // Xu ly truy van
        int q = sc3.nextInt();

        while (q-- > 0) {
            String maMH = sc3.next();

            System.out.println("BANG DIEM MON "
                    + mapMH.get(maMH).getTen() + ":");

            for (BangDiem x : arr) {
                if (x.getMaMon().equals(maMH)) {
                    System.out.println(x);
                }
            }
        }

        sc1.close();
        sc2.close();
        sc3.close();
    }
}