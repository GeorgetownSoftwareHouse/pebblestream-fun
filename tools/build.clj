;; Writes a model's PebbleScript, kept in JSON Notation, into its PSOSF
;; worksheet files, using the official converter in the PSOSF libraries
;; (pebblestream.directives.notation). Every annotation is converted to text,
;; converted back to JSON Notation, and compared with the source, so a lossy
;; conversion stops the build.
;;
;;   bb -cp PSOSF/directives/src:PSOSF/src build.clj NOTATION.json FOLDER...

(ns build
  (:require [clojure.string :as string]
            [pebblestream.directives.notation :as n]
            [psosf.csv :as csv]
            [psosf.field :as field]
            [psosf.json :as json]))

(defn- fail! [msg data]
  (binding [*out* *err*] (println msg (pr-str data)))
  (System/exit 1))

(defn annotation-text
  "JSON Notation items -> annotation text, via the official converter, with a round trip."
  [sheet column items]
  (if (empty? items)
    ""
    (let [{:strs [ok text errors]} (n/notation->text items)]
      (when-not ok (fail! "to-text failed:" {:sheet sheet :column column :errors errors}))
      (let [{:strs [ok notation warnings errors]} (n/text->notation text)]
        (when-not ok (fail! "to-json failed:" {:sheet sheet :column column :errors errors}))
        (when (seq warnings) (fail! "to-json warned:" {:sheet sheet :column column :warnings warnings}))
        (when-not (= items notation)
          (fail! "round trip changed the annotation:" {:sheet sheet :column column :source items :back notation})))
      text)))

(defn rewrite-sheet! [folder sheet columns]
  (let [file    (str folder "/" sheet ".csv")
        records (csv/read-records (slurp file))
        headers (nth records 3)]
    (when-not (= (set headers) (set (keys columns)))
      (fail! "headers and annotations differ:" {:sheet sheet :headers headers :annotated (keys columns)}))
    (spit file (csv/write-records
                (assoc records 0 (mapv #(field/write-text (annotation-text sheet % (get columns %))) headers))))))

(let [[src & folders] *command-line-args*
      spec (json/read-str (slurp src))]
  (doseq [folder folders, [sheet columns] spec]
    (rewrite-sheet! folder sheet columns))
  (println "Wrote" (count spec) "worksheets' annotations into" (count folders)
           "folder(s) with the official converter; every annotation round-tripped."))
