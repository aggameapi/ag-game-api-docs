import java.net.HttpURLConnection;
import java.net.Proxy;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;

class Providers {
    public static void main(String[] args) throws Exception {
        var url = URI.create("http://127.0.0.1:48765/game/v5/providers").toURL();
        var request = (HttpURLConnection) url.openConnection(Proxy.NO_PROXY);
        request.setRequestMethod("POST");
        request.setConnectTimeout(3000);
        request.setReadTimeout(3000);
        request.setInstanceFollowRedirects(false);
        request.setRequestProperty("Content-Type", "application/json");
        request.setDoOutput(true);
        var body = Arrays.asList(args).contains("--invalid") ? "{\"invalid\":true}" : "{}";
        try (var output = request.getOutputStream()) {
            output.write(body.getBytes(StandardCharsets.UTF_8));
        }
        int status = request.getResponseCode();
        // Print the whole response envelope without a third-party JSON library.
        try (var input = status >= 400 ? request.getErrorStream() : request.getInputStream()) {
            String text = input == null ? "HTTP " + status : new String(input.readAllBytes(), StandardCharsets.UTF_8);
            if (status != 200) {
                throw new IllegalStateException(text);
            }
            System.out.println(text);
        } finally {
            request.disconnect();
        }
    }
}
