package ptit.code.class_relationships.j06003;

import java.util.*;

class SinhVien {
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
    public String toString() {
        return ma + " " + ten + " " + sdt;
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

        int q = sc.nextInt();

        while (q-- > 0) {
            int k = sc.nextInt();

            System.out.println("DANH SACH NHOM " + k + ":");

            for (SinhVien x : arr) {
                if (x.getNhom() == k) {
                    System.out.println(x);
                }
            }

            System.out.println("Bai tap dang ky: " + baiTap[k]);
        }
    }
}
