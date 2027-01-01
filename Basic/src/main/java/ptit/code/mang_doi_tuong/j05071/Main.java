package ptit.code.mang_doi_tuong.j05071;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

class ThanhPho {
    private String ten;
    private long giaCuoc;

    public ThanhPho(String ten, long giaCuoc) {
        this.ten = ten;
        this.giaCuoc = giaCuoc;
    }

    public String getTen() {
        return ten;
    }

    public long getGiaCuoc() {
        return giaCuoc;
    }
}

class CuocGoi {
    private String sdt;
    private ThanhPho tp;
    private long soPhut;
    private long thanhTien;

    public CuocGoi(String sdt, String batDau, String ketThuc, ThanhPho thanhPho) {
        this.sdt = sdt;
        this.soPhut = cal(ketThuc) - cal(batDau);

        if(sdt.charAt(0) != '0') {
            this.soPhut = (soPhut + 3 - 1) / 3;
        }

        this.tp = thanhPho;
        this.thanhTien = this.soPhut * tp.getGiaCuoc();
    }

    private long cal(String time) {
        String[] arr = time.trim().split(":");
        return Long.parseLong(arr[0]) * 60 + Long.parseLong(arr[1]);
    }

    @Override
    public String toString() {
        return sdt + " " + tp.getTen() + " " + soPhut + " " + thanhTien;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        Map<String, ThanhPho> mp = new HashMap<>();

        int n = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= n; ++i) {
            String ma = sc.nextLine().trim();
            String ten = sc.nextLine().trim();
            long giaCuoc = Long.parseLong(sc.nextLine());

            ThanhPho tp = new ThanhPho(ten, giaCuoc);
            mp.put(ma, tp);
        }

        ArrayList<CuocGoi> arr = new ArrayList<>();
        ThanhPho noiMang = new ThanhPho("Noi mang", 800);

        int m = Integer.parseInt(sc.nextLine());
        for (int i = 1; i <= m; ++i) {
            String sdt = sc.next(), batDau = sc.next(), ketThuc = sc.next();
            ThanhPho tp;

            if(sdt.charAt(0) == '0') {
                String maVung = sdt.substring(1, 3);
                tp = mp.get(maVung);
            }
            else {
                tp = noiMang;
            }
            arr.add(new CuocGoi(sdt, batDau, ketThuc, tp));
        }

        for (CuocGoi cg : arr) {
            System.out.println(cg);
        }
    }
}
