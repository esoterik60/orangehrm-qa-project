package orangehrm.core;

/**
 * Central place for everything that can change between runs.
 * Override from the command line, e.g. -Dheadless=false -Dtimeout=20
 */
public final class Config {

    public static final String BASE_URL = System.getProperty("baseUrl", "https://opensource-demo.orangehrmlive.com");
    public static final int TIMEOUT_SECONDS = Integer.parseInt(System.getProperty("timeout", "15"));
    public static final boolean HEADLESS = Boolean.parseBoolean(System.getProperty("headless", "true"));
    public static final int WINDOW_WIDTH = 1400;
    public static final int WINDOW_HEIGHT = 900;

    private Config() {
    }
}
