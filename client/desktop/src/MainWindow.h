#pragma once

#include <QMainWindow>
#include <QNetworkAccessManager>
#include <QJsonArray>
#include <QJsonObject>
#include <QStackedWidget>

class QLineEdit;
class QListWidget;
class QLabel;
class QPushButton;

class MainWindow final : public QMainWindow {
    Q_OBJECT

public:
    explicit MainWindow(QWidget *parent = nullptr);

private slots:
    void login();
    void loadTeams();
    void selectTeam();
    void createTeam();
    void createWorkspace();
    void startWorkspace();
    void openWorkspace();
    void handleReply();

private:
    void buildLoginPage();
    void buildDashboardPage();
    void request(const QString &method, const QString &path, const QJsonObject &body = {});
    void setStatus(const QString &text);
    void updateTeams(const QJsonArray &teams);
    void updateWorkspaces(const QJsonArray &workspaces);

    QNetworkAccessManager network_;
    QStackedWidget *pages_ = nullptr;
    QLineEdit *serverEdit_ = nullptr;
    QLineEdit *emailEdit_ = nullptr;
    QLineEdit *passwordEdit_ = nullptr;
    QLabel *statusLabel_ = nullptr;
    QListWidget *teamsList_ = nullptr;
    QListWidget *workspacesList_ = nullptr;
    QString token_;
    QString selectedTeamId_;
};
