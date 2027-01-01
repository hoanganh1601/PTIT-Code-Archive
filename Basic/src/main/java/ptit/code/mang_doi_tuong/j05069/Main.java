package ptit.code.mang_doi_tuong.j05069;

import java.util.HashMap;
import java.util.Scanner;

class CauLacBo {
    private String ma, ten;
    private long giaVe;

    public CauLacBo(String ma, String ten, long giaVe) {
        this.ma = ma;
        this.ten = ten;
        this.giaVe = giaVe;
    }

    public String getTen() {
        return ten;
    }

    public long getGiaVe() {
        return giaVe;
    }
}

class TranDau {
    private String ma;
    private long soFan;
    private CauLacBo clb;

    public TranDau(String ma, long soFan, CauLacBo clb) {
        this.ma = ma;
        this.soFan = soFan;
        this.clb = clb;
    }

    @Override
    public String toString() {
        return ma + " " + clb.getTen() + " " + clb.getGiaVe() * soFan;

    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        HashMap<String, CauLacBo> map = new HashMap<>();
        int n = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= n; ++i) {
            String ma = sc.nextLine();
            String ten = sc.nextLine();
            long gia = Long.parseLong(sc.nextLine());
            map.put(ma, new CauLacBo(ma, ten, gia));
        }

        int m = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= m; ++i) {
            String ma = sc.next();
            long soFan = sc.nextLong();

            String check = ma.substring(1, 3);
            TranDau td = new TranDau(ma, soFan, map.get(check));
            System.out.println(td);
        }
    }
}

