-- ============================================================================
-- SCHÉMA POSTGRESQL OPTIMISÉ POUR GMAIL + MINDSDB
-- ============================================================================
-- Description: Base de données pour classification emails avec IA
-- Date: Décembre 2024
-- ============================================================================

-- Extension pour recherche full-text
CREATE EXTENSION IF NOT EXISTS pg_trgm;
CREATE EXTENSION IF NOT EXISTS btree_gin;

-- ============================================================================
-- TABLE: labels (Les 108 libellés de votre classification)
-- ============================================================================

CREATE TABLE labels (
    label_id SERIAL PRIMARY KEY,
    label_name VARCHAR(255) NOT NULL UNIQUE,
    category VARCHAR(100) NOT NULL,           -- Catégorie principale (AI_OUTID, PRO, etc.)
    parent_label_id INTEGER REFERENCES labels(label_id),
    level INTEGER NOT NULL DEFAULT 1,         -- Niveau hiérarchique (1, 2, 3)
    description TEXT,
    keywords TEXT[],                          -- Mots-clés associés
    color VARCHAR(20),                        -- Couleur pour UI
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index pour recherche rapide
CREATE INDEX idx_labels_category ON labels(category);
CREATE INDEX idx_labels_parent ON labels(parent_label_id);
CREATE INDEX idx_labels_name ON labels(label_name);
CREATE INDEX idx_labels_keywords ON labels USING GIN(keywords);

-- ============================================================================
-- TABLE: emails (Métadonnées des emails)
-- ============================================================================

CREATE TABLE emails (
    email_id SERIAL PRIMARY KEY,
    gmail_id VARCHAR(255) NOT NULL UNIQUE,    -- ID Gmail unique
    thread_id VARCHAR(255),                    -- ID du fil de discussion
    subject TEXT,
    sender_email VARCHAR(255) NOT NULL,
    sender_name VARCHAR(255),
    recipient_email VARCHAR(255),
    cc_emails TEXT[],
    bcc_emails TEXT[],
    received_date TIMESTAMP NOT NULL,
    snippet TEXT,                              -- Extrait de l'email
    body_preview TEXT,                         -- Aperçu du corps (500 premiers caractères)
    has_attachments BOOLEAN DEFAULT FALSE,
    attachment_count INTEGER DEFAULT 0,
    attachment_types TEXT[],                   -- Types de PJ: ['pdf', 'jpg', etc.]
    is_read BOOLEAN DEFAULT FALSE,
    is_starred BOOLEAN DEFAULT FALSE,
    is_important BOOLEAN DEFAULT FALSE,
    is_spam BOOLEAN DEFAULT FALSE,
    importance_score INTEGER DEFAULT 0,        -- Score d'importance (0-10)
    original_labels TEXT[],                    -- Libellés Gmail originaux
    sentiment VARCHAR(20),                     -- 'positive', 'negative', 'neutral'
    language VARCHAR(10),                      -- 'fr', 'en', etc.
    word_count INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_synced_at TIMESTAMP
);

-- Index pour performances
CREATE INDEX idx_emails_gmail_id ON emails(gmail_id);
CREATE INDEX idx_emails_thread_id ON emails(thread_id);
CREATE INDEX idx_emails_sender ON emails(sender_email);
CREATE INDEX idx_emails_date ON emails(received_date DESC);
CREATE INDEX idx_emails_importance ON emails(importance_score DESC);
CREATE INDEX idx_emails_unread ON emails(is_read) WHERE is_read = FALSE;
CREATE INDEX idx_emails_starred ON emails(is_starred) WHERE is_starred = TRUE;

-- Index full-text search sur sujet et snippet
CREATE INDEX idx_emails_subject_search ON emails USING GIN(to_tsvector('french', subject));
CREATE INDEX idx_emails_snippet_search ON emails USING GIN(to_tsvector('french', snippet));

-- ============================================================================
-- TABLE: email_labels (Association emails <-> labels, many-to-many)
-- ============================================================================

CREATE TABLE email_labels (
    email_label_id SERIAL PRIMARY KEY,
    email_id INTEGER NOT NULL REFERENCES emails(email_id) ON DELETE CASCADE,
    label_id INTEGER NOT NULL REFERENCES labels(label_id) ON DELETE CASCADE,
    confidence_score DECIMAL(3,2) DEFAULT 0.00,  -- Score de confiance de la classification (0.00-1.00)
    assigned_by VARCHAR(50) DEFAULT 'manual',     -- 'manual', 'ai', 'rule'
    assigned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(email_id, label_id)
);

-- Index pour jointures rapides
CREATE INDEX idx_email_labels_email ON email_labels(email_id);
CREATE INDEX idx_email_labels_label ON email_labels(label_id);
CREATE INDEX idx_email_labels_confidence ON email_labels(confidence_score DESC);

-- ============================================================================
-- TABLE: classification_rules (Règles de classification automatique)
-- ============================================================================

CREATE TABLE classification_rules (
    rule_id SERIAL PRIMARY KEY,
    rule_name VARCHAR(255) NOT NULL,
    label_id INTEGER NOT NULL REFERENCES labels(label_id),
    rule_type VARCHAR(50) NOT NULL,            -- 'sender', 'subject', 'keyword', 'domain'
    pattern TEXT NOT NULL,                     -- Pattern à matcher (regex, exact, contains)
    match_type VARCHAR(20) DEFAULT 'contains', -- 'exact', 'contains', 'regex', 'domain'
    priority INTEGER DEFAULT 100,              -- Priorité d'application (1 = plus haute)
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index pour recherche rapide
CREATE INDEX idx_rules_label ON classification_rules(label_id);
CREATE INDEX idx_rules_active ON classification_rules(is_active) WHERE is_active = TRUE;
CREATE INDEX idx_rules_priority ON classification_rules(priority);

-- ============================================================================
-- TABLE: email_responses (Suggestions de réponses générées)
-- ============================================================================

CREATE TABLE email_responses (
    response_id SERIAL PRIMARY KEY,
    email_id INTEGER NOT NULL REFERENCES emails(email_id) ON DELETE CASCADE,
    response_text TEXT NOT NULL,
    response_tone VARCHAR(50),                 -- 'professional', 'friendly', 'formal'
    confidence_score DECIMAL(3,2),
    was_used BOOLEAN DEFAULT FALSE,
    user_feedback VARCHAR(20),                 -- 'helpful', 'not_helpful', 'modified'
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_responses_email ON email_responses(email_id);

-- ============================================================================
-- TABLE: email_summaries (Résumés automatiques)
-- ============================================================================

CREATE TABLE email_summaries (
    summary_id SERIAL PRIMARY KEY,
    email_id INTEGER REFERENCES emails(email_id) ON DELETE CASCADE,
    label_id INTEGER REFERENCES labels(label_id),
    summary_type VARCHAR(50) NOT NULL,         -- 'single_email', 'daily', 'weekly', 'category'
    summary_text TEXT NOT NULL,
    start_date TIMESTAMP,
    end_date TIMESTAMP,
    email_count INTEGER DEFAULT 1,
    importance_level VARCHAR(20),              -- 'high', 'medium', 'low'
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_summaries_email ON email_summaries(email_id);
CREATE INDEX idx_summaries_label ON email_summaries(label_id);
CREATE INDEX idx_summaries_type ON email_summaries(summary_type);
CREATE INDEX idx_summaries_date ON email_summaries(generated_at DESC);

-- ============================================================================
-- TABLE: alerts (Alertes configurées)
-- ============================================================================

CREATE TABLE alerts (
    alert_id SERIAL PRIMARY KEY,
    alert_name VARCHAR(255) NOT NULL,
    alert_type VARCHAR(50) NOT NULL,           -- 'keyword', 'sender', 'importance', 'label'
    conditions JSONB NOT NULL,                 -- Conditions de déclenchement
    notification_method VARCHAR(50),           -- 'email', 'webhook', 'log'
    notification_target VARCHAR(255),          -- Email ou URL webhook
    is_active BOOLEAN DEFAULT TRUE,
    last_triggered_at TIMESTAMP,
    trigger_count INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_alerts_active ON alerts(is_active) WHERE is_active = TRUE;

-- ============================================================================
-- TABLE: alert_triggers (Historique des alertes déclenchées)
-- ============================================================================

CREATE TABLE alert_triggers (
    trigger_id SERIAL PRIMARY KEY,
    alert_id INTEGER NOT NULL REFERENCES alerts(alert_id) ON DELETE CASCADE,
    email_id INTEGER NOT NULL REFERENCES emails(email_id) ON DELETE CASCADE,
    triggered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    notification_sent BOOLEAN DEFAULT FALSE
);

CREATE INDEX idx_triggers_alert ON alert_triggers(alert_id);
CREATE INDEX idx_triggers_email ON alert_triggers(email_id);
CREATE INDEX idx_triggers_date ON alert_triggers(triggered_at DESC);

-- ============================================================================
-- TABLE: scheduled_digests (Résumés planifiés)
-- ============================================================================

CREATE TABLE scheduled_digests (
    digest_id SERIAL PRIMARY KEY,
    digest_name VARCHAR(255) NOT NULL,
    schedule_type VARCHAR(20) NOT NULL,        -- 'daily', 'weekly', 'monthly'
    schedule_time TIME NOT NULL,               -- Ex: '19:20:00'
    schedule_day INTEGER,                      -- Jour de la semaine (0-6) pour weekly
    label_filter INTEGER[] DEFAULT NULL,       -- Filtrer par labels (NULL = tous)
    include_categories TEXT[],                 -- Catégories à inclure
    recipient_email VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    last_sent_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_digests_active ON scheduled_digests(is_active) WHERE is_active = TRUE;

-- ============================================================================
-- TABLE: digest_history (Historique des résumés envoyés)
-- ============================================================================

CREATE TABLE digest_history (
    history_id SERIAL PRIMARY KEY,
    digest_id INTEGER NOT NULL REFERENCES scheduled_digests(digest_id) ON DELETE CASCADE,
    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    email_count INTEGER,
    summary_text TEXT,
    status VARCHAR(20) DEFAULT 'sent'          -- 'sent', 'failed', 'skipped'
);

CREATE INDEX idx_history_digest ON digest_history(digest_id);
CREATE INDEX idx_history_date ON digest_history(sent_at DESC);

-- ============================================================================
-- TABLE: ai_interactions (Historique des interactions avec l'agent IA)
-- ============================================================================

CREATE TABLE ai_interactions (
    interaction_id SERIAL PRIMARY KEY,
    query_text TEXT NOT NULL,
    query_type VARCHAR(50),                    -- 'classification', 'search', 'summary', 'suggestion'
    response_text TEXT,
    model_used VARCHAR(100) DEFAULT 'gemini-2.0-flash',
    tokens_used INTEGER,
    processing_time_ms INTEGER,
    success BOOLEAN DEFAULT TRUE,
    error_message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_interactions_type ON ai_interactions(query_type);
CREATE INDEX idx_interactions_date ON ai_interactions(created_at DESC);

-- ============================================================================
-- VUES UTILES
-- ============================================================================

-- Vue: Emails non lus avec leurs labels
CREATE OR REPLACE VIEW v_unread_emails AS
SELECT 
    e.email_id,
    e.gmail_id,
    e.subject,
    e.sender_email,
    e.sender_name,
    e.received_date,
    e.importance_score,
    array_agg(DISTINCT l.label_name) as labels,
    array_agg(DISTINCT l.category) as categories
FROM emails e
LEFT JOIN email_labels el ON e.email_id = el.email_id
LEFT JOIN labels l ON el.label_id = l.label_id
WHERE e.is_read = FALSE
GROUP BY e.email_id
ORDER BY e.received_date DESC;

-- Vue: Résumé par catégorie (dernier mois)
CREATE OR REPLACE VIEW v_category_summary AS
SELECT 
    l.category,
    COUNT(DISTINCT e.email_id) as email_count,
    COUNT(DISTINCT CASE WHEN e.is_read = FALSE THEN e.email_id END) as unread_count,
    COUNT(DISTINCT CASE WHEN e.is_important = TRUE THEN e.email_id END) as important_count,
    MAX(e.received_date) as latest_email
FROM labels l
LEFT JOIN email_labels el ON l.label_id = el.label_id
LEFT JOIN emails e ON el.email_id = e.email_id
WHERE e.received_date >= CURRENT_DATE - INTERVAL '30 days'
GROUP BY l.category
ORDER BY email_count DESC;

-- Vue: Emails nécessitant une réponse (pas de réponse après 5 jours)
CREATE OR REPLACE VIEW v_pending_responses AS
SELECT 
    e.email_id,
    e.gmail_id,
    e.subject,
    e.sender_email,
    e.received_date,
    CURRENT_DATE - e.received_date::date as days_waiting,
    array_agg(DISTINCT l.label_name) as labels
FROM emails e
LEFT JOIN email_labels el ON e.email_id = el.email_id
LEFT JOIN labels l ON el.label_id = l.label_id
LEFT JOIN email_responses er ON e.email_id = er.email_id
WHERE 
    e.received_date < CURRENT_DATE - INTERVAL '5 days'
    AND NOT EXISTS (
        SELECT 1 FROM email_responses er2 
        WHERE er2.email_id = e.email_id AND er2.was_used = TRUE
    )
    AND e.is_spam = FALSE
GROUP BY e.email_id
ORDER BY e.received_date;

-- ============================================================================
-- FONCTIONS UTILES
-- ============================================================================

-- Fonction: Calculer le score d'importance d'un email
CREATE OR REPLACE FUNCTION calculate_importance_score(
    p_sender_email VARCHAR,
    p_subject TEXT,
    p_has_attachments BOOLEAN,
    p_is_starred BOOLEAN
) RETURNS INTEGER AS $$
DECLARE
    v_score INTEGER := 0;
BEGIN
    -- Expéditeurs importants (+5)
    IF p_sender_email LIKE '%@impots.gouv%' 
       OR p_sender_email LIKE '%@urssaf%' 
       OR p_sender_email LIKE '%banque%' THEN
        v_score := v_score + 5;
    END IF;
    
    -- Mots-clés urgents dans le sujet (+3)
    IF p_subject ILIKE '%urgent%' 
       OR p_subject ILIKE '%impayé%' 
       OR p_subject ILIKE '%échéance%'
       OR p_subject ILIKE '%mise en demeure%' THEN
        v_score := v_score + 3;
    END IF;
    
    -- Email marqué comme étoile (+2)
    IF p_is_starred THEN
        v_score := v_score + 2;
    END IF;
    
    -- A des pièces jointes (+1)
    IF p_has_attachments THEN
        v_score := v_score + 1;
    END IF;
    
    -- Limiter le score entre 0 et 10
    IF v_score > 10 THEN
        v_score := 10;
    END IF;
    
    RETURN v_score;
END;
$$ LANGUAGE plpgsql;

-- Fonction: Mettre à jour le timestamp updated_at automatiquement
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Triggers pour updated_at
CREATE TRIGGER update_labels_updated_at BEFORE UPDATE ON labels
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_emails_updated_at BEFORE UPDATE ON emails
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_rules_updated_at BEFORE UPDATE ON classification_rules
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ============================================================================
-- COMMENTAIRES SUR LES TABLES
-- ============================================================================

COMMENT ON TABLE labels IS 'Les 108 libellés organisés hiérarchiquement';
COMMENT ON TABLE emails IS 'Métadonnées de tous les emails Gmail';
COMMENT ON TABLE email_labels IS 'Association many-to-many emails <-> labels';
COMMENT ON TABLE classification_rules IS 'Règles de classification automatique';
COMMENT ON TABLE email_responses IS 'Suggestions de réponses générées par IA';
COMMENT ON TABLE email_summaries IS 'Résumés automatiques d\'emails';
COMMENT ON TABLE alerts IS 'Configuration des alertes personnalisées';
COMMENT ON TABLE alert_triggers IS 'Historique des alertes déclenchées';
COMMENT ON TABLE scheduled_digests IS 'Configuration des résumés planifiés';
COMMENT ON TABLE digest_history IS 'Historique des résumés envoyés';
COMMENT ON TABLE ai_interactions IS 'Log des interactions avec l\'agent IA';

-- ============================================================================
-- FIN DU SCHÉMA
-- ============================================================================
