package ptit.code.class_relationships.j06007;

import java.util.*;

class GiangVien {
    private String ma, ten;
    private double gioChuan;

    public GiangVien(String ma, String ten) {
        this.ma = ma;
        this.ten = ten;
        this.gioChuan = 0;
    }

    public String getMa() {
        return ma;
    }

    public void addGioChuan(double gio) {
        this.gioChuan += gio;
    }

    @Override
    public String toString() {
        return ten + " " + String.format(Locale.US, "%.2f", gioChuan);
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        sc.useLocale(Locale.US);

        LinkedHashMap<String, GiangVien> map = new LinkedHashMap<>();

        int n = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= n; ++i) {
            sc.nextLine();
        }

        int m = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= m; ++i) {
            String ma = sc.next();
            String ten = sc.nextLine().trim();

            GiangVien gv = new GiangVien(ma, ten);
            map.put(gv.getMa(), gv);
        }

        int k = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= k; ++i) {
            String maGV = sc.next();
            String maMH = sc.next();
            double gio = sc.nextDouble();

            map.get(maGV).addGioChuan(gio);
        }

        for (GiangVien x : map.values()) {
            System.out.println(x);
        }
    }
}