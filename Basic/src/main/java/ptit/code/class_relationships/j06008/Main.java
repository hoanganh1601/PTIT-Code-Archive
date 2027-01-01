package ptit.code.class_relationships.j06008;

import java.util.*;

class LopHocPhan {
    private String maGV, tenMH;
    private double gioChuan;

    public LopHocPhan(String maGV, String tenMH, double gioChuan) {
        this.maGV = maGV;
        this.tenMH = tenMH;
        this.gioChuan = gioChuan;
    }

    public String getMaGV() {
        return maGV;
    }

    public double getGioChuan() {
        return gioChuan;
    }

    @Override
    public String toString() {
        return tenMH + " " + gioChuan;
    }
}

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        sc.useLocale(Locale.US);

        HashMap<String, String> mapMH = new HashMap<>();
        HashMap<String, String> mapGV = new HashMap<>();
        ArrayList<LopHocPhan> arr = new ArrayList<>();

        int n = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= n; ++i) {
            String ma = sc.next();
            String ten = sc.nextLine().trim();

            mapMH.put(ma, ten);
        }

        int m = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= m; ++i) {
            String ma = sc.next();
            String ten = sc.nextLine().trim();

            mapGV.put(ma, ten);
        }

        int k = Integer.parseInt(sc.nextLine());

        for (int i = 1; i <= k; ++i) {
            String maGV = sc.next();
            String maMH = sc.next();
            double gioChuan = sc.nextDouble();

            arr.add(new LopHocPhan(maGV, mapMH.get(maMH), gioChuan));
        }

        String query = sc.next();

        System.out.println("Giang vien: " + mapGV.get(query));

        double total = 0;

        for (LopHocPhan x : arr) {
            if (x.getMaGV().equals(query)) {
                System.out.println(x);
                total += x.getGioChuan();
            }
        }

        System.out.printf(Locale.US, "Tong: %.2f%n", total);
    }
}
