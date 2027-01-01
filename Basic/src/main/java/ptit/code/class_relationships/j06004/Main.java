package ptit.code.class_relationships.j06004;

import java.util.*;

class SinhVien implements Comparable<SinhVien> {
    private String ma, ten, sdt;
    private int nhom;

    public SinhVien(String ma, String ten, String sdt, int nhom) {
        this.ma = ma;
        this.ten = ten;
        this.sdt = sdt;
        this.nhom = nhom;
    }

    public int getNhom() {
        return nhom;
    }

    @Override
    public int compareTo(SinhVien o) {
        return this.ma.compareTo(o.ma);
    }

    @Override
    public String toString() {
        return ma + " " + ten + " " + sdt + " " + nhom;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int n = sc.nextInt();
        int m = sc.nextInt();
        sc.nextLine();

        ArrayList<SinhVien> arr = new ArrayList<>();

        for (int i = 0; i < n; ++i) {
            arr.add(new SinhVien(
                    sc.nextLine(),
                    sc.nextLine(),
                    sc.nextLine(),
                    Integer.parseInt(sc.nextLine())
            ));
        }

        String[] baiTap = new String[m + 1];

        for (int i = 1; i <= m; ++i) {
            baiTap[i] = sc.nextLine();
        }

        Collections.sort(arr);

        for (SinhVien x : arr) {
            System.out.println(x + " " + baiTap[x.getNhom()]);
        }
    }
}
