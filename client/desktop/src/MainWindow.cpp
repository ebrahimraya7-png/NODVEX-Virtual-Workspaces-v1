#include "MainWindow.h"

#include <QApplication>
#include <QJsonDocument>
#include <QJsonObject>
#include <QLabel>
#include <QLineEdit>
#include <QListWidget>
#include <QMessageBox>
#include <QNetworkRequest>
#include <QNetworkReply>
#include <QProcess>
#include <QPushButton>
#include <QSettings>
#include <QVBoxLayout>
#include <QHBoxLayout>
#include <QInputDialog>

MainWindow::MainWindow(QWidget *parent) : QMainWindow(parent) {
    setWindowTitle("NODVEX - Collaborative Virtual Workspace");
    pages_ = new QStackedWidget(this);
    setCentralWidget(pages_);
    buildLoginPage();
    buildDashboardPage();
    pages_->setCurrentIndex(0);
}

void MainWindow::buildLoginPage() {
    auto *page = new QWidget;
    auto *layout = new QVBoxLayout(page);
    layout->setContentsMargins(180, 120, 180, 120);
    auto *title = new QLabel("NODVEX");
    title->setStyleSheet("font-size: 34px; font-weight: 700; color: #5d5fef;");
    title->setAlignment(Qt::AlignCenter);
    auto *subtitle = new QLabel("One environment. Every mind. Shared power.");
    subtitle->setAlignment(Qt::AlignCenter);
    serverEdit_ = new QLineEdit("http://127.0.0.1:8000");
    emailEdit_ = new QLineEdit;
    passwordEdit_ = new QLineEdit;
    passwordEdit_->setEchoMode(QLineEdit::Password);
    auto *loginButton = new QPushButton("Sign in");
    statusLabel_ = new QLabel;
    statusLabel_->setAlignment(Qt::AlignCenter);
    layout->addWidget(title);
    layout->addWidget(subtitle);
    layout->addSpacing(30);
    layout->addWidget(serverEdit_);
    layout->addWidget(emailEdit_);
    layout->addWidget(passwordEdit_);
    layout->addWidget(loginButton);
    layout->addWidget(statusLabel_);
    connect(loginButton, &QPushButton::clicked, this, &MainWindow::login);
    pages_->addWidget(page);
}

void MainWindow::buildDashboardPage() {
    auto *page = new QWidget;
    auto *layout = new QHBoxLayout(page);
    auto *left = new QWidget;
    auto *leftLayout = new QVBoxLayout(left);
    leftLayout->addWidget(new QLabel("<b>Teams</b>"));
    teamsList_ = new QListWidget;
    leftLayout->addWidget(teamsList_);
    auto *createTeamButton = new QPushButton("Create team");
    leftLayout->addWidget(createTeamButton);
    auto *right = new QWidget;
    auto *rightLayout = new QVBoxLayout(right);
    rightLayout->addWidget(new QLabel("<b>Virtual workspaces</b>"));
    workspacesList_ = new QListWidget;
    rightLayout->addWidget(workspacesList_);
    auto *actions = new QHBoxLayout;
    auto *createWorkspaceButton = new QPushButton("Create workspace");
    auto *startButton = new QPushButton("Start");
    auto *openButton = new QPushButton("Open VNC");
    actions->addWidget(createWorkspaceButton);
    actions->addWidget(startButton);
    actions->addWidget(openButton);
    rightLayout->addLayout(actions);
    layout->addWidget(left, 1);
    layout->addWidget(right, 3);
    connect(teamsList_, &QListWidget::itemSelectionChanged, this, &MainWindow::selectTeam);
    connect(createTeamButton, &QPushButton::clicked, this, &MainWindow::createTeam);
    connect(createWorkspaceButton, &QPushButton::clicked, this, &MainWindow::createWorkspace);
    connect(startButton, &QPushButton::clicked, this, &MainWindow::startWorkspace);
    connect(openButton, &QPushButton::clicked, this, &MainWindow::openWorkspace);
    pages_->addWidget(page);
}

void MainWindow::request(const QString &method, const QString &path, const QJsonObject &body) {
    QNetworkRequest request(QUrl(serverEdit_->text().trimmed() + path));
    request.setHeader(QNetworkRequest::ContentTypeHeader, "application/json");
    if (!token_.isEmpty()) {
        request.setRawHeader("Authorization", ("Bearer " + token_).toUtf8());
    }
    QByteArray data = QJsonDocument(body).toJson(QJsonDocument::Compact);
    QNetworkReply *reply = nullptr;
    if (method == "GET") {
        reply = network_.get(request);
    } else if (method == "POST") {
        reply = network_.post(request, data);
    }
    if (reply) {
        connect(reply, &QNetworkReply::finished, this, &MainWindow::handleReply);
    }
}

void MainWindow::login() {
    setStatus("Signing in...");
    QJsonObject body{{"email", emailEdit_->text()}, {"password", passwordEdit_->text()}};
    request("POST", "/auth/login", body);
}

void MainWindow::handleReply() {
    auto *reply = qobject_cast<QNetworkReply *>(sender());
    if (!reply) return;
    const QByteArray data = reply->readAll();
    const QJsonDocument document = QJsonDocument::fromJson(data);
    const QString requestPath = reply->request().url().path();
    if (reply->error() != QNetworkReply::NoError) {
        setStatus(QString::fromUtf8(data));
        reply->deleteLater();
        return;
    }
    const QJsonObject object = document.object();
    if (object.contains("access_token")) {
        token_ = object.value("access_token").toString();
        pages_->setCurrentIndex(1);
        loadTeams();
    } else if (object.contains("id") && object.contains("slug")) {
        loadTeams();
    } else if (object.contains("id") && object.contains("team_id")) {
        request("GET", "/teams/" + selectedTeamId_ + "/workspaces");
    } else if (document.isArray()) {
        if (requestPath == "/teams") {
            updateTeams(document.array());
        } else if (requestPath.endsWith("/workspaces")) {
            updateWorkspaces(document.array());
        }
    }
    reply->deleteLater();
}

void MainWindow::loadTeams() {
    request("GET", "/teams");
}

void MainWindow::selectTeam() {
    auto *item = teamsList_->currentItem();
    if (!item) return;
    selectedTeamId_ = item->data(Qt::UserRole).toString();
    request("GET", "/teams/" + selectedTeamId_ + "/workspaces");
}

void MainWindow::createTeam() {
    bool ok = false;
    const QString name = QInputDialog::getText(this, "Create team", "Team name", QLineEdit::Normal, "", &ok);
    if (!ok || name.isEmpty()) return;
    const QString slug = name.toLower().replace(' ', '-');
    request("POST", "/teams", {{"name", name}, {"slug", slug}});
}

void MainWindow::createWorkspace() {
    if (selectedTeamId_.isEmpty()) return;
    bool ok = false;
    const QString name = QInputDialog::getText(this, "Create workspace", "Workspace name", QLineEdit::Normal, "", &ok);
    if (!ok || name.isEmpty()) return;
    request("POST", "/teams/" + selectedTeamId_ + "/workspaces",
            {{"name", name}, {"os_image", "ubuntu-server"}, {"cpu_cores", 2},
             {"memory_mb", 2048}, {"disk_gb", 20}});
}

void MainWindow::startWorkspace() {
    auto *item = workspacesList_->currentItem();
    if (!item || selectedTeamId_.isEmpty()) return;
    request("POST", "/teams/" + selectedTeamId_ + "/workspaces/" +
                        item->data(Qt::UserRole).toString() + "/start");
}

void MainWindow::openWorkspace() {
    auto *item = workspacesList_->currentItem();
    if (!item) return;
    const int port = item->data(Qt::UserRole + 1).toInt();
    if (port <= 0) {
        QMessageBox::warning(this, "Workspace", "Start the workspace before opening it.");
        return;
    }
    QProcess::startDetached("vncviewer", {QString("127.0.0.1:%1").arg(port)});
}

void MainWindow::setStatus(const QString &text) {
    statusLabel_->setText(text);
}

void MainWindow::updateTeams(const QJsonArray &teams) {
    teamsList_->clear();
    for (const auto &value : teams) {
        const QJsonObject team = value.toObject();
        auto *item = new QListWidgetItem(team.value("name").toString());
        item->setData(Qt::UserRole, team.value("id").toString());
        teamsList_->addItem(item);
    }
}

void MainWindow::updateWorkspaces(const QJsonArray &workspaces) {
    workspacesList_->clear();
    for (const auto &value : workspaces) {
        const QJsonObject workspace = value.toObject();
        auto *item = new QListWidgetItem(
            workspace.value("name").toString() + " [" + workspace.value("status").toString() + "]");
        item->setData(Qt::UserRole, workspace.value("id").toString());
        item->setData(Qt::UserRole + 1, workspace.value("vnc_port").toInt());
        workspacesList_->addItem(item);
    }
}
