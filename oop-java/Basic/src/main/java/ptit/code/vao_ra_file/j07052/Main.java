package ptit.code.vao_ra_file.j07052;

import java.io.*;
import java.util.*;
import java.text.DecimalFormat;

class ThiSinh implements Comparable<ThiSinh> {
    private String ma, ten;
    private double uuTien, diemXT;

    public ThiSinh(String ma, String ten, double toan, double ly, double hoa) {
        this.ma = ma;
        this.ten = chuanHoa(ten);

        switch (ma.substring(0, 3)) {
            case "KV1": uuTien = 0.5; break;
            case "KV2": uuTien = 1.0; break;
            case "KV3": uuTien = 2.5; break;
        }

        double tong = 2 * toan + ly + hoa + uuTien;

        this.diemXT = Math.round(tong * 10) / 10.0;
    }

    private String chuanHoa(String s) {
        String[] words = s.trim().toLowerCase().split("\\s+");
        StringBuilder sb = new StringBuilder();

        for (String x : words) {
            sb.append(Character.toUpperCase(x.charAt(0)))
                    .append(x.substring(1))
                    .append(" ");
        }

        return sb.toString().trim();
    }

    public double getDiemXT() {
        return diemXT;
    }

    @Override
    public int compareTo(ThiSinh o) {
        int cmp = Double.compare(o.diemXT, this.diemXT);

        if (cmp != 0) return cmp;

        return this.ma.compareTo(o.ma);
    }

    @Override
    public String toString() {
        DecimalFormat df = new DecimalFormat("0.#");

        return ma + " " + ten + " " + df.format(uuTien) + " " + df.format(diemXT);
    }
}

public class Main {
    public static void main(String[] args) throws IOException {
        Locale.setDefault(Locale.US);

        Scanner sc = new Scanner(new File("THISINH.in"));

        int n = Integer.parseInt(sc.nextLine().trim());

        ArrayList<ThiSinh> arr = new ArrayList<>();

        for (int i = 0; i < n; ++i) {
            arr.add(new ThiSinh(
                    sc.nextLine().trim(),
                    sc.nextLine(),
                    Double.parseDouble(sc.nextLine().trim()),
                    Double.parseDouble(sc.nextLine().trim()),
                    Double.parseDouble(sc.nextLine().trim())
            ));
        }

        int k = Integer.parseInt(sc.nextLine().trim());
        Collections.sort(arr);

        double diemChuan = arr.get(Math.min(k, n) - 1).getDiemXT();

        System.out.printf("%.1f%n", diemChuan);

        for (ThiSinh x : arr) {
            String status = x.getDiemXT() >= diemChuan ? "TRUNG TUYEN" : "TRUOT";
            System.out.println(x + " " + status);
        }

        sc.close();
    }
}
