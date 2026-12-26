#include "MainWindow.h"

#include <QApplication>
#include <QCommandLineParser>
#include <QJsonDocument>
#include <QJsonObject>
#include <QNetworkAccessManager>
#include <QNetworkReply>
#include <QNetworkRequest>
#include <QTimer>

int main(int argc, char *argv[]) {
    QApplication app(argc, argv);
    app.setOrganizationName("NODVEX");
    app.setApplicationName("NODVEX Desktop");
    app.setApplicationVersion("0.1.0");

    QCommandLineParser parser;
    parser.setApplicationDescription("NODVEX desktop client");
    parser.addHelpOption();
    const QCommandLineOption checkServerOption(
        "check-server",
        "Check a NODVEX server health endpoint and exit.",
        "url");
    parser.addOption(checkServerOption);
    parser.process(app);

    if (parser.isSet("check-server")) {
        const QUrl healthUrl(parser.value("check-server").trimmed() + "/health");
        if (!healthUrl.isValid()) {
            return 2;
        }
        auto *manager = new QNetworkAccessManager(&app);
        auto *reply = manager->get(QNetworkRequest(healthUrl));
        QObject::connect(reply, &QNetworkReply::finished, [&app, reply]() {
            const QJsonObject object =
                QJsonDocument::fromJson(reply->readAll()).object();
            const bool healthy =
                reply->error() == QNetworkReply::NoError &&
                object.value("status").toString() == "ok";
            reply->deleteLater();
            app.exit(healthy ? 0 : 1);
        });
        QTimer::singleShot(5000, &app, [&app]() {
            app.exit(1);
        });
        return app.exec();
    }

    MainWindow window;
    window.resize(1180, 720);
    window.show();
    return app.exec();
}
