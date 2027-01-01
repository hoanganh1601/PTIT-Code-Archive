package ptit.code.vao_ra_file.j07028;

import java.io.File;
import java.io.FileNotFoundException;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Scanner;

class MonHoc {
    private String ma, ten;

    public MonHoc(String ma, String ten) {
        this.ma = ma;
        this.ten = ten;
    }
}

class GiangVien {
    private String ma, ten;
    private double tongGioChuan;

    public GiangVien(String ma, String ten) {
        this.ma = ma;
        this.ten = ten;
        this.tongGioChuan = 0;
    }

    public String getMa() {
        return ma;
    }

    public String getTen() {
        return ten;
    }

    public void updateGio(double gioChuan) {
        this.tongGioChuan += gioChuan;
    }

    @Override
    public String toString() {
        return ten + " " + String.format("%.2f", tongGioChuan);
    }
}


public class Main {
    public static void main(String[] args) throws FileNotFoundException {
        Scanner sc1 = new Scanner(new File("MONHOC.in"));
        Scanner sc2 = new Scanner(new File("GIANGVIEN.in"));
        Scanner sc3 = new Scanner(new File("GIOCHUAN.in"));

        HashMap<String, MonHoc> map1 = new HashMap<>();
        LinkedHashMap<String, GiangVien> map2 = new LinkedHashMap<>();

        int n = Integer.parseInt(sc1.nextLine());
        for (int i = 1; i <= n; ++i) {
            String ma = sc1.next(), ten = sc1.nextLine().trim();
            map1.put(ma, new MonHoc(ma, ten));
        }

        int m = Integer.parseInt(sc2.nextLine());
        for (int i = 1; i <= m; ++i) {
            String ma = sc2.next(), ten = sc2.nextLine().trim();
            map2.put(ma, new GiangVien(ma, ten));
        }

        int q = Integer.parseInt(sc3.nextLine());
        for (int i = 1; i <= q; ++i) {
            String maGV = sc3.next(), maMH = sc3.next();
            double gioChuan = sc3.nextDouble();

            map2.get(maGV).updateGio(gioChuan);
        }

        for(Map.Entry<String, GiangVien> entry : map2.entrySet()) {
            System.out.println(entry.getValue());
        }

        sc1.close();
        sc2.close();
        sc3.close();
    }
}
