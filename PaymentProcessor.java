public class PaymentProcessor {
    private String billingApiUrl;

    public PaymentProcessor(String apiUrl) {
        this.billingApiUrl = apiUrl;
    }

    public boolean processPayment(String user, double amount) {
        System.out.println("Java Microservice: Processing payment for " + user + " amounting to $" + amount);
        // Здесь могла бы быть логика обращения к банковскому эквайрингу
        return true;
    }
}